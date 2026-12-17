### Magick Performance

Custom Performance Evaluation Module made for GMI

### Documentation

- [How it works](docs/how-it-works.md)
- [Permissions](docs/permissions.md)
- [Changes in pull request 2](docs/changes.md)
- [Test report 16-17 Dec 2026](docs/test-report-2026-12-16.md)
- [Deploying](DEPLOY.md)

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch main
bench install-app magick_performance
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/magick_performance
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit
