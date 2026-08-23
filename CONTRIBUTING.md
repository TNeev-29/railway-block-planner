# Contributing

`main` is the protected baseline for the original project. Never commit directly to `main`, force-push it, or delete it.

1. Create a focused branch from `main`, for example `feature/report-export` or `fix/scheduling-window`.
2. Install dependencies described in `README.md`.
3. Add or update tests when behavior changes.
4. Run backend checks and `npm run build` before opening a pull request. GitHub Actions will repeat these checks automatically.
5. Open a pull request from your branch. Changes are kept separate until reviewed and merged.
6. Describe the user impact and validation performed.

Do not commit credentials, generated builds, local databases, or private operational data.

Pull requests should not replace or remove the original implementation without an explicit maintainer decision. Prefer additive changes, migrations, or clearly isolated alternatives.

Maintainers review each pull request for correctness, usefulness, tests, privacy, and preservation of the existing behavior before merging. Passing CI is required but does not replace human review.
