# Contributing

The most useful things you can send, in order:

1. **A wrong credit.** A tip that says someone said something they didn't, or links to a page that doesn't back it up.
2. **A better source.** The person's own interview, talk or book in place of a report about it.
3. **A tip from your own craft** that the library is missing, with a source people can open.

## Changing or adding a tip

- Follow the format in [CONVENTIONS.md](CONVENTIONS.md). Each tip needs a Rule and a Source with a confidence label. Aim for a Why and an Apply too.
- Write in your own words. Quote rarely, under 15 words, with credit.
- Open the page you cite. Don't cite pirated copies.
- Tip IDs never change. Give a new tip the next free number in its file.
- If you used an AI, say so in the pull request, and check its sources yourself first.

Then run both of these. They need Python 3.11 or later and nothing else.

```bash
python tools/check_library.py
python -m unittest discover tests
```

If you add or remove tips or sources, the first one tells you which counts in INDEX.md to update.

## Good first changes

- Tips with no Apply line. The checker prints how many each skillset has.
- Sources still marked `unverified`: `grep -rn "unverified" --include=sources.md .`
- Anything listed in [meta/gaps.md](meta/gaps.md).
