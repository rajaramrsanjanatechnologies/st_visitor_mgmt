### ST Visitor Management

ST Visitor Management is a native Frappe v16 / ERPNext v16 application for reception, security and host operations.

#### Included Release 1 capabilities

- Visitor arrival, action, exit, employee notification and thermal visitor slip.
- Employee, Contact, Address and Customer connections.
- Configurable categories, purposes, locations and gates.
- Invitations, opaque revocable visitor passes and append-only gate checkpoint logs.
- Security blacklist and incident register.
- Reception, Security, Manager, Administrator and Auditor roles.
- Overdue visit monitoring and safe email retry after a default outgoing account is configured.
- Visitor Identity and Visit records, approval rules, notification rules and logs.
- Active visitor and emergency-evacuation reports, policy acceptance and opt-in privacy retention.

See `docs/` for architecture, DocType catalog, relationships, permissions, operations and deployment checklist.

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench install-app st_visitor_mgmt
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/visitor_management
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade
### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.


### License

mit
