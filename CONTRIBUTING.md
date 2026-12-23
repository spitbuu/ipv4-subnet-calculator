# Contributing

Bug reports and focused improvements are welcome.

1. Open an issue describing the problem and a reproducible example.
2. Create a branch for your change.
3. Run `python3 -m unittest discover -v` from the repository root.
4. Open a pull request describing the change and its tests.

Keep the tool offline and dependency-free. Add tests for changes to subnet
calculations or CLI behavior, including boundary prefixes such as /31 and /32.
