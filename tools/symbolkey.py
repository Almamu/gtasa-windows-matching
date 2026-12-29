#!/usr/bin/env python3
"""A symbol's key: its name as a stable lookup key, the same from cl's MSVC names and from Itanium ones.

usage: symbolkey.py <readable> [<linker name>]   (prints the key; for trying the rule out)

A decorated name changes with things that don't change the symbol: cl encodes a member's access (a public static
datum is `@@2`, a private one `@@0`; a public method `QAE`, a private one `AAE`), so making a member public renames
it. A modding framework that finds functions and data by name (gtasamf, which reads the symbols file) needs a name
that doesn't. The key is the qualified name and, for a function, its parameter types and a method's `const`, and
nothing else:

    ?LoadCdDirectory@CStreaming@@SAXPBDH@Z   public: static void __cdecl CStreaming::LoadCdDirectory(char const *, int)
    _ZN10CStreaming15LoadCdDirectoryEPKci    CStreaming::LoadCdDirectory(char const*, int)
        both: CStreaming::LoadCdDirectory(char const*,int)
    ?ms_files@CStreaming@@0PAUCStreamingFile@@A   private: static struct CStreamingFile *CStreaming::ms_files
        CStreaming::ms_files
    ?Magnitude@CVector@@QBEMXZ    public: float __thiscall CVector::Magnitude(void) const
        CVector::Magnitude() const

The rule, applied to the demangled form (llvm-undname's for cl's names, llvm-cxxfilt's for Itanium ones):

1. Left out: the access (`public: ` `protected: ` `private: `), `static `, `virtual `, the return type, the calling
   convention (`__cdecl` `__stdcall` `__thiscall` `__fastcall` `__vectorcall` `__clrcall`), `__ptr64`, and the
   `class ` `struct ` `union ` `enum ` keywords in types.
2. `(void)` is `()`; cl's `__int64` is `long long` (`unsigned __int64` is `unsigned long long`).
3. Spaces: one, and only between two characters that can be in a name (letters, digits, `_`); none elsewhere
   (`char const *` and `char const*` are both `char const*`; `int, int` is `int,int`).
4. A datum is its qualified name; a function its qualified name, `(`, its parameters, `)`, then ` const` for a const
   method.
5. No key: cl's special names (`` `vftable' ``, `` `scalar deleting destructor' ``, `` `string' ``...) and Itanium's
   (`vtable for`, `typeinfo for`, `guard variable for`, thunks). One key names one address: where it comes out for
   several (Itanium's constructor and destructor variants), the complete-object one (C1, D1) keeps it, else none.
6. A C name (not decorated) is its own key.

The rule is gtasamf's (its symbols-file contract, "Keys"); gtasa-android-matching and gtasa-ps2-matching's exporters
follow it too, so one key finds a symbol in every build's file.
"""
import re
import sys

CALLING = ("__cdecl", "__stdcall", "__thiscall", "__fastcall", "__vectorcall", "__clrcall")
ACCESS = re.compile(r"^(?:(?:public|protected|private): )?")
KEYWORDS = re.compile(r"\b(?:class|struct|union|enum) ")
NAMECHAR = re.compile(r"[A-Za-z0-9_]")
COMPLETE = re.compile(r"(?:C1|D1)E")  # Itanium's complete-object constructor and destructor


def _depth_scan(text):
    """(index, char, depth) for each character, depth counting (), <> and []."""
    depth = 0
    for i, c in enumerate(text):
        if c in ")>]":
            depth -= 1
        yield i, c, depth
        if c in "(<[":
            depth += 1


def _spaces(text):
    """Rule 3: one space only between two name characters."""
    text = re.sub(r"\s+", " ", text.strip())
    out = []
    for i, c in enumerate(text):
        if c == " ":
            prev, nxt = text[i - 1] if i else "", text[i + 1] if i + 1 < len(text) else ""
            if prev and nxt and NAMECHAR.match(prev) and NAMECHAR.match(nxt):
                out.append(" ")
            continue
        out.append(c)
    return "".join(out)


def _types(text):
    text = KEYWORDS.sub("", text)
    text = text.replace("__ptr64", "")
    text = re.sub(r"\bunsigned __int64\b", "unsigned long long", text)
    text = re.sub(r"\b__int64\b", "long long", text)
    return text


def _function_split(text):
    """(head, params, tail) of a function's readable form, or None for a datum: the parameter list is the top-level
    (...) whose head isn't an `operator()` name."""
    level = 0
    start = None
    for i, c in enumerate(text):
        if c == "(":
            if level == 0 and start is None and not text[:i].endswith("operator"):
                start = i
            level += 1
        elif c == ")":
            level -= 1
            if level == 0 and start is not None:
                return text[:start], text[start + 1:i], text[i + 1:]
    return None


def _qualified_tail(head):
    """The qualified name at the end of head, without the return type and calling convention before it: what follows
    the last top-level space, `*` or `&` (an `operator ...` name keeps its spaces)."""
    for conv in CALLING:
        at = head.rfind(conv + " ")
        if at >= 0:
            return head[at + len(conv) + 1:].strip()
    op = re.search(r"(?:[A-Za-z0-9_:<>,~]*::)?operator\b.*$", head)
    if op:
        return head[op.start():].strip()  # `operator new`, `X::operator+`: the name keeps its spaces
    cut = -1
    for i, c, depth in _depth_scan(head):
        if depth == 0 and c in " *&":
            cut = i
    return head[cut + 1:].strip()


def key(readable, name=None):
    """The key of a symbol with this readable form, or None for no key. A C name (not decorated: no `?`, no `_Z`)
    is its own key; a decorated name without a readable form (the demangler couldn't read it) has none."""
    if readable is None:
        return None if name is None or name.startswith(("?", "_Z")) else name
    text = readable.strip()
    if text.startswith("`") or re.match(r"^(?:vtable|typeinfo|VTT|guard variable|construction vtable|"
                                        r"(?:non-)?virtual thunk|covariant return thunk) ", text):
        return None
    if "`" in text and "operator" not in text:
        return None  # cl's special members (`vftable', `scalar deleting destructor', local statics)
    text = ACCESS.sub("", text)
    text = re.sub(r"^(?:static |virtual )+", "", text)
    text = _types(text)
    parts = _function_split(text)
    if parts is None:
        return _spaces(_qualified_tail(text))
    head, params, tail = parts
    qname = _qualified_tail(head)
    params = "" if params.strip() == "void" else params
    const = " const" if re.search(r"\bconst\s*$", tail) else ""
    return _spaces(qname) + "(" + _spaces(params) + ")" + const



def assign(symbols):
    """{name: key} for [(address, name, readable)], one key naming one address (rule 5): where a key comes out for
    several addresses, the one whose Itanium name is a complete-object constructor or destructor (C1, D1) keeps it,
    else none does."""
    by_key = {}
    for address, name, readable in symbols:
        k = key(readable, name)
        if k is not None:
            by_key.setdefault(k, {}).setdefault(address, []).append(name)
    out = {}
    for k, places in by_key.items():
        if len(places) == 1:
            for names in places.values():
                for n in names:
                    out[n] = k
            continue
        complete = [a for a, names in places.items() if any(n.startswith("_Z") and COMPLETE.search(n) for n in names)]
        if len(complete) == 1:
            for n in places[complete[0]]:
                out[n] = k
    return out

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(key(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
