[![Twitter](https://img.shields.io/twitter/follow/KiwiTCMS.svg)](https://twitter.com/KiwiTCMS)


Kiwi TCMS Enterprise Edition
============================

This repository contains downstream distribution for the
[Kiwi TCMS](http://kiwitcms.org) open source test management
system, dubbed *Enterprise Edition*, which contains the following changes:

* Based on `kiwitcms/kiwitcms` Docker image
* **Compatible only with PostgreSQL !!!**
* Versioned static files
* Render Mermaid.js diagrams in Markdown fenced code blocks as PNG.
  Controlled via `settings.MERMAID_RENDERER_URL`. Example
    ```
        See an example flowchart below:

        ```mermaid
        flowchart LR
            Start --> Stop
        ```
    ```
* Add-ons:
  - [certbot](https://certbot.eff.org/) - for working with Let's Encrypt SSL certificates
    and the helper command `/Kiwi/bin/lets-encrypt`
  - [dj-database-url](https://github.com/jacobian/dj-database-url) - DB configuration
    via the `DATABASE_URL` environment variable
  - [django-oauth-toolkit](https://django-oauth-toolkit.readthedocs.io/) - OAuth 2.1
    authorization server for the MCP endpoint
  - [django-python3-ldap](https://github.com/etianen/django-python3-ldap) -
    LDAP authentication backend
  - [django-ses](https://github.com/django-ses/django-ses) - Amazon SES email backend
  - [django-storages](https://github.com/jschneier/django-storages) - storage backends
  - [kiwitcms-github-app](https://github.com/kiwitcms/github-app/) - extra integration
    with GitHub
  - [kiwitcms-tenants](https://github.com/kiwitcms/tenants/) - multi-tenant support
  - [kiwitcms-trackers-integration](https://github.com/kiwitcms/trackers-integration/) -
    integration with extra issue trackers
  - [mount-s3](https://github.com/awslabs/mountpoint-s3) - mount an S3 bucket locally (needs FUSE):

    On Ubuntu/Debian based hosts start the container like this:
    ```
    $ docker run --device /dev/fuse --cap-add SYS_ADMIN --security-opt apparmor:unconfined hub.kiwitcms.eu/kiwitcms/enterprise
    ```

    On a Fedora/RHEL based host try this:
    ```
    $ docker run --device /dev/fuse --cap-add SYS_ADMIN --security-opt label=disable hub.kiwitcms.eu/kiwitcms/enterprise
    ```

    Compose equivalent:
    ```yaml
    devices:
      - "/dev/fuse:/dev/fuse"
    cap_add:
      - SYS_ADMIN
    security_opt:
      - label=disable
    ```

    Then inside the running container:
    ```bash
    $ id
    uid=1001(kiwitcms) gid=1001(kiwitcms) groups=1001(kiwitcms)

    $ export AWS_ACCESS_KEY_ID="......."
    $ export AWS_SECRET_ACCESS_KEY="..."

    $ mount-s3 --read-only --region us-east-1 --endpoint-url https://s3.amazonaws.com --force-path-style [--prefix prefix/path/] <bucket-name> /Kiwi/mnt/
    bucket <bucket-name> is mounted at /Kiwi/mnt/

    $ ls -l /Kiwi/mnt/
    $ umount /Kiwi/mnt/
    ```
  - [pg_dump](https://www.postgresql.org/docs/19/app-pgdump.html),
    [psql](https://www.postgresql.org/docs/current/app-psql.html) binaries in multiple versions:

    ```
    /usr/pgsql-16/bin/psql
    /usr/pgsql-16/bin/pg_dump

    /usr/pgsql-17/bin/psql
    /usr/pgsql-17/bin/pg_dump

    /usr/pgsql-18/bin/psql
    /usr/pgsql-18/bin/pg_dump

    /usr/pgsql-19/bin/psql
    /usr/pgsql-19/bin/pg_dump
    ```
  - [psycopg-pool](https://www.psycopg.org/psycopg3/docs/advanced/pool.html) - support for Postgres connection pools
  - [restic](https://restic.readthedocs.io/) - fast and secure backup program
  - [sentry-sdk](https://docs.sentry.io/platforms/python/integrations/django/) - automatic error reporting with Sentry
  - [social-auth-app-django](https://github.com/python-social-auth/social-app-django) -
    extra [authentication backends](http://python-social-auth.readthedocs.io/en/latest/backends/index.html#supported-backends)
    - `SOCIAL_AUTH_WHITELISTED_DOMAINS` - list of domains allowed to login via OAuth,
      e.g. `["company.com"]`; **default: []** which allows all domains
    - `SOCIAL_AUTH_WHITELISTED_EMAILS` - list of email addresses allowed to login via
      OAuth; **default: []** which allows all email addresses
    - Leave both lists empty to preserve the default behavior. When either list is
      non-empty, an OAuth user must match an entry in one of the non-empty lists to
      be allowed to login
* Supported environment variables, configurable on the container:
  - `DATABASE_URL` - short-hand database connection configuration, according to this
    [this URL schema](https://github.com/jazzband/dj-database-url#url-schema); Replaces individual
    database configuration via settings override, see
    [example](https://github.com/kiwitcms/enterprise/blob/master/docker-compose.testing)
  - `KIWI_SECRET_KEY` - the value for `settings.SECRET_KEY` which MUST always be kept secret
  - `KIWI_TENANTS_DOMAIN` - FQDN for the multi-tenant configuration, e.g. *tcms.my-company.org*,
    see [kiwitcms-tenants](https://github.com/kiwitcms/tenants/#dns-configuration) for more info
  - `NGX_DENY_INCLUDE`  - full path to a list of `deny <ip>;` directives; **default: /dev/null**.
     **IMPORTANT:** this file is included inside NGINX configuration verbatim
  - `NGX_AUTHENTICATED_RATE`  - req/sec for authenticated URLs; **default: 300 r/s**
  - `NGX_AUTHENTICATED_BURST` - burst rate for authenticated URLs; **default: 100**
  - `NGX_STATIC_RATE`  - req/sec for static files; **default: 300 r/s**
  - `NGX_STATIC_BURST` - burst rate for static files; **default: 100**
  - `NGX_UPLOADS_RATE` - req/sec for uploaded files; **default: 10 r/s**
  - `NGX_UPLOADS_BURST`- burst rate for uploaded files; **default: 10**
  - `NGX_ERRORS_RATE`  - req/sec for URLs resulting in 4xx, 5xx errors; **default: 1 r/m**
  - `NGX_ERRORS_BURST` - burst rate for URLs resulting in 4xx, 5xx errors; **default: 1**
  - `NGX_CSP_SCRIPT_SRC`- extra value for the `Content-Security-Policy` header `script-src`
    directive; **default: ""**

While the software itself is open source we do not provide public
access to the resulting `kiwitcms/enterprise` container image.
This is made available only to our subscribers, see https://kiwitcms.org/containers/
and https://kiwitcms.org/#subscriptions for more information.

If you want to use Kiwi TCMS free of charge head to http://kiwitcms.org!


Initial configuration
---------------------

1. Create your *docker-compose.yml* similar to our
   [docker-compose.testing](https://github.com/kiwitcms/enterprise/blob/master/docker-compose.testing).
   Make sure to define the `KIWI_TENANTS_DOMAIN` environment variable.
2. Once your containers are running execute:

    ```
    docker exec -it web /Kiwi/manage.py initial_setup
    ```

   **NOTE:** the domain value provided during `initial_setup` should be the same or one-level up from
   the value of `KIWI_TENANTS_DOMAIN`.

For more information see
https://kiwitcms.readthedocs.io/en/latest/installing_docker.html#initial-configuration-of-running-container
and https://github.com/kiwitcms/tenants/#first-boot-configuration

3. For initial configuration or renewal of Let's Encrypt SSL certificates execute the command:

    ```
    docker exec -it -u0 web /Kiwi/bin/lets-encrypt <first-addon-fqdn> <second-addon-fqdn> <etc>
    ```

   - the value of `KIWI_TENANTS_DOMAIN` will be the primary domain on the SSL certificate
   - the wild-card value *.`KIWI_TENANTS_DOMAIN` will be the secondary domain on the SSL certificate
   - additional domain names may be specified as arguments
   - **WARNINGS:**:
       - This script will ask you to configure 2 things:
           1) The answer to ACME challenge as a DNS record
           2) The answer to ACME challenge as a static file under /Kiwi/static/.well-known/acme-challenge/
       - You need to bind-mount `/etc/letsencrypt/` and `/Kiwi/ssl/` inside the container
         if you want the Let's Encrypt certificates to persist a restart
       - For full control you may want to execute the `certbot` command directly however
         pay attention to file & directories permissions and ownership!


Hacking and customization
-------------------------

In case you need to customize and extend the container image we recommend to use the
existing image as a baseline and incorporate all of your changes on top of it. For example
create a `Dockerfile` like so:

```
FROM hub.kiwitcms.eu/kiwitcms/enterprise

# your own changes go here
```

then build your own image with the command
`docker build -f Dockerfile.customized -t kiwitcms/customized .`.


Rebuilding from source is not recommended b/c it will result in slightly different images
compared to what we provide online to subscribers. There is no way for the Kiwi TCMS team
to test or provide any guarantees on container images rebuilt by anyone but us!

In the event that you need to do so then use the `make docker-image` command and watchout
for errors during the build process. The buildroot generally needs Python 3,
the `make` and `docker` commands, the `wheel` and `twine` Python packages.


Changelog
---------

### v17.4-mt

- Based on Kiwi TCMS v17.4
- Update django-oauth-toolkit from 3.4.1 to 3.4.2
- Update django-ses from 4.9.1 to 4.10.0
- Update kiwitcms-tenants from 4.13.0 to 4.14.0
- Update sentry-sdk from 2.75.0 to 3.0.2
- Update social-auth-app-django from 8.1.0 to 8.2.0
- Add API token management. New tokens default to 7 days validity
- Add `auth_allowed` to the social auth pipeline and document
  `SOCIAL_AUTH_WHITELISTED_DOMAINS` / `SOCIAL_AUTH_WHITELISTED_EMAILS`
  settings
- Add util-linux-core inside container, provides the ``umount`` command
- Assign the name ``kiwitcms`` to the existing uid 1001 inside container
- Document example usage of mount-s3 command
- Use normalized `$uri` inside NGINX config


### v17.3-mt

- Based on Kiwi TCMS v17.3
- Update django-ses from 4.9.0 to 4.9.1
- Update kiwitcms-tenants from 4.12.0 to 4.13.0 which
  includes security related updates for the underlying
  kiwitcms-django-storages and a `TenantS3Storage` storage backend


### v17.2-mt

- Based on Kiwi TCMS v17.2
- Update certbot from 5.9.0 to 5.10.0
- Update kiwitcms-tenants from 4.10.4 to 4.12.0
- Update sentry-sdk from 2.74.0 to 2.75.0
- Update social-auth-app-django from 7.2.0 to 8.1.0
- Add title attribute to social auth login icons
- Align MCP tool error handling with django-modern-rpc 2.2
- Pass `request.user` to `KiwiTCMSHandlerMixin.inspect_rpc_args()`


### v17.1-mt

- Based on Kiwi TCMS v17.1
- Update kiwitcms-tenants from 4.10.3 to 4.10.4
- Update sentry-sdk from 2.73.0 to 2.74.0
- Add How To menu entry for Model Context Protocol
- Return 4xx for invalid MCP HTTP requests
- Redirect to login page instead of ISE 500 for failed OAuth logins
- Order tenants by primary key in management commands
- Add explicit note for `KIWI_SECRET_KEY` in README. See
  [GHSA-m9h5-c637-cpcg](https://github.com/kiwitcms/kiwitcms/security/advisories/GHSA-m9h5-c637-cpcg)


### v17.0-mt

- Based on Kiwi TCMS v17.0
- Update Python runtime from 3.12 to 3.14
- Update certbot from 5.8.0 to 5.9.0
- Update django-ses from 4.8.0 to 4.9.0
- Update kiwitcms-tenants from 4.10.0 to 4.10.3
- Update sentry-sdk from 2.71.0 to 2.72.0
- Update social-auth-app-django from 6.1.0 to 7.2.0
- Keep automatic name normalization in social-auth pipeline
- Add Model Context Protocol server with OAuth 2.1 authorization.
  Available under `https://<kiwitcms-host>/mcp/`
- Add API Help menu to navbar
- Add Model Context Protocol menu to navbar
- Add Privacy Policy menu under Help menu item
- Add `remove_stale_tenant_tokens` management command
- Add django-oauth-toolkit add-on
- Remove django-prometheus add-on


### v16.6-mt (07 Oct 2026)

- Based on Kiwi TCMS v16.6
- Update kiwitcms-tenants from 4.7.1 to 4.10.0
- Update psycopg-pool from 3.3.1 to 3.3.3
- Update sentry-sdk from 2.69.2 to 2.71.0
- Update social-auth-app-django from 6.0.1 to 6.1.0


### v16.5.1-mt (20 Sep 2026)

- Based on Kiwi TCMS v16.5
- Improve checks for requests to `/uploads/`
- Multiple fixes for issues reported by ShellCheck
- Update sentry-sdk from 2.68.1 to 2.69.2


### v16.5-mt (17 Sep 2026)

- Based on Kiwi TCMS v16.5
- Add `PASSWORD_RESET_ENABLED` setting
- Add `restic` command inside container
- Add `mount-s3` command inside container
- Remove the social-auth-kerberos add-on
- Route requests to `/uploads/` internally and check for permissions
- Redirect all login requests through `public.schema/accounts/login/`
- Update social-auth-app-django from 5.9.0 to 6.0.1
- Explicitly `dnf update` when building the container


### v16.4-mt (07 Sep 2026)

- Based on Kiwi TCMS v16.4
- Update certbot from 5.7.0 to 5.8.0
- Update django-ses from 4.7.2 to 4.8.0
- Update sentry-sdk from 2.68.0 to 2.68.1
- Fix `TypeError` on `/accounts/passwordreset/` when `PASSWORD_LOGIN_ENABLED=False`


### v16.3-mt (24 Aug 2026)

- Based on Kiwi TCMS v16.3
- Update kiwitcms-trackers-integration from 1.4.0 to 1.5.0
- Update sentry-sdk from 2.66.0 to 2.68.0


### v16.2.1-mt (23 Jul 2026)

- Based on Kiwi TCMS v16.2
- Revert social-auth-app-django back to 5.9.0. Fixes
  [Issue #4466](https://github.com/kiwitcms/kiwitcms/issues/4466)
- Update kiwitcms-tenants from 4.7.0 to 4.7.1


### v16.2-mt (22 Jul 2026)

- Based on Kiwi TCMS v16.2
- Update certbot from 5.6.0 to 5.7.0
- Update kiwitcms-tenants from 4.5.0 to 4.7.0
- Update sentry-sdk from 2.63.0 to 2.66.0
- Update social-auth-app-django from 5.9.0 to 6.0.0 - login views now only accept
  POST requests!
- Refactor social-auth login buttons to forms


### v16.1-mt (24 Jun 2026)

- Based on Kiwi TCMS v16.1
- Compatible with Django 6
- Update kiwitcms-github-app from 2.2.2 to 2.3.0
- Update kiwitcms-tenants from 4.4.4 to 4.5.0
- Update kiwitcms-trackers-integration from 1.3.1 to 1.4.0
- Update sentry-sdk from 2.61.1 to 2.63.0


### v16.0-mt (04 Jun 2026)

- Based on Kiwi TCMS v16.0
- Update Python runtime from 3.11 to 3.12
- Update certbot from 5.4.0 to 5.6.0
- Update django-prometheus from 2.4.1 to 2.5.0
- Update kiwitcms-github-app from 2.1.0 to 2.2.2
- Update kiwitcms-tenants from 4.4.1 to 4.4.4
- Update kiwitcms-trackers-integration from 1.2.1 to 1.3.1
- Update psycopg-pool from 3.3.0 to 3.3.1
- Update sentry-sdk from 2.54.0 to 2.61.1
- Update social-auth-kerberos from 0.3.0 to 0.3.2
- Update social-auth-app-django from 5.7.0 to 5.9.0
- Remove OpenResty override
- Remove requirement for setuptools<82
- Honor container ENV variable `NGX_DENY_INCLUDE`
- Don't use legacy syntax in Dockerfile
- Provide sample SSL configuration for Postgres and
  configure Kiwi TCMS to connect to it securely. Closes
  [Issue #2413](https://github.com/kiwitcms/kiwitcms/issues/2413)


### v15.4-mt (17 Mar 2026)

- Based on Kiwi TCMS v15.4
- Update certbot from 5.2.2 to 5.4.0
- Update django-ses from 4.6.0 to 4.7.2
- Update dj-database-url from 3.1.0 to 3.1.2
- Update sentry-sdk[django] from 2.50.0 to 2.54.0


### v15.3-mt (28 Jan 2026)

- Based on Kiwi TCMS v15.3
- Update certbot from 5.2.1 to 5.2.2
- Update django-ses from 4.4.0 to 4.6.0
- Update dj-database-url from 3.0.1 to 3.1.0
- Update kiwitcms-tenants from 4.3.0 to 4.4.1
- Update sentry-sdk[django] from 2.47.0 to 2.50.0
- Update social-auth-app-django from 5.6.0 to 5.7.0
- Update workaround for .map files b/c of newer pdfmake
- Remove workaround for missing wheel packages for xmlsec


### v15.2-mt (06 Dec 2025)

- Based on Kiwi TCMS v15.2
- Update certbot from 5.1.0 to 5.2.1
- Update kiwitcms-trackers-integration from 1.1.0 to 1.2.1
- Update psycopg-pool from 3.2.6 to 3.3.0
- Update sentry-sdk[django] from 2.42.1 to 2.47.0
- Use a different way to override the password reset page
- Close connection requests to bogus URLs


### v15.1.1-mt (30 Oct 2025)

- Based on Kiwi TCMS v15.1
- Quick-fix: Temporary disable password reset override to avoid infinite loop


### v15.1-mt (24 Oct 2025)

- Based on Kiwi TCMS v15.1
- Update certbot from 4.2.0 to 5.1.0
- Update kiwitcms-tenants from 4.2.0 to 4.3.0
- Update sentry-sdk from 2.38.0 to 2.42.1
- Update social-auth-app-django from 5.5.1 to 5.6.0
- Redirect `/admin/login/` to `/accounts/login/`
- Add 'Export as CSV' dropdown on `/admin/auth/user/` page
- Add `PASSWORD_LOGIN_ENABLED` setting


### v15.0-mt (23 Sep 2025)

- Based on Kiwi TCMS v15.0
- Update certbot from 4.1.1 to 4.2.0 in the certbot group
- Update django-python3-ldap from 0.15.8 to 0.16.1
- Update kiwitcms-tenants from 4.1.0 to 4.2.0
- Update sentry-sdk from 2.32.0 to 2.38.0
- Remove certbot-dns-* plugins as dependencies
- Redesign bin/lets-encrypt script for wild-card certificates


### v14.3-mt (03 Jul 2025)

- Based on Kiwi TCMS v14.3
- Update certbot-* from 4.0.0 to 4.1.1
- Update dj-database-url from 2.3.0 to 3.0.1
- Update django-prometheus from 2.3.1 to 2.4.1
- Update sentry-sdk from 2.26.1 to 2.32.0
- Update social-auth-app-django from 5.4.3 to 5.5.1


### v14.2-mt (23 Apr 2025)

- Based on Kiwi TCMS v14.2
- Update certbot-* from 3.2.0 to 4.0.0
- Update kiwitcms-github-app from 2.0.1 to 2.1.0
- Update kiwitcms-tenants from 4.0.0 to 4.1.0
- Update sentry-sdk from 2.22.0 to 2.26.1
- Add django-storages[s3] as a dependency
- Add psycopg-pool as a dependency
- Add a `show_version` command for `manage.py`
- Allow additional `script-src` for `Content-Security-Policy` header
  to be specified via the `NGX_CSP_SCRIPT_SRC` environment variable
- Workaround missing wheel packages for xmlsec v1.3.15, see
  https://github.com/xmlsec/python-xmlsec/issues/344
- Pin xmlsec to v1.3.14


### v14.1-mt (10 Mar 2025)

- Based on Kiwi TCMS v14.1
- Update certbot-* from 3.1.0 to 3.2.0
- Update sentry-sdk from 2.20.0 to 2.22.0
- Update social-auth-app-django from 5.4.2 to 5.4.3
- Add new setting `MERMAID_RENDERER_URL`


### v14.0-mt (05 Feb 2025)

- Based on Kiwi TCMS v14.0
- Remove dependency on ``dict-hash`` package
- Update certbot-* from 3.0.1 to 3.1.0
- Update django-ses from 4.3.0 to 4.4.0
- Update sentry-sdk from 2.19.0 to 2.20.0
- Update kiwitcms-tenants from 3.2.1 to 4.0.0
- Replace deprecated ``STATICFILES_STORAGE`` setting


### v13.7-mt (04 Dec 2024)

- Based on Kiwi TCMS v13.7
- Add dependency on ``dict-hash`` package
- Update django-ses from 4.2.0 to 4.3.0
- Update dj-database-url from 2.2.0 to 2.3.0
- Update certbot from 2.11.0 to 3.0.1
- Update certbot-dns-* plugins from 2.11.0 to 3.0.1
- Update sentry-sdk from 2.16.0 to 2.19.0


### v13.6-mt (12 Oct 2024)

- Based on Kiwi TCMS v13.6
- Update django-ses from 4.1.0 to 4.2.0
- Update kiwitcms-tenants from 3.1.0 to 3.2.1
- Update sentry-sdk from 2.12.0 to 2.16.0
- Update value for `Content-Security-Policy` header to match
  upstream Kiwi TCMS


### v13.5-mt (07 Aug 2024)

- Based on Kiwi TCMS v13.5
- Update django-python3-ldap from 0.15.6 to 0.15.8
- Update kiwitcms-github-app from 2.0.0 to 2.0.1
- Update kiwitcms-tenants from 3.0.0 to 3.1.0
- Update kiwitcms-trackers-integration from 0.7.0 to 1.0.0
- Update sentry-sdk from 2.5.1 to 2.12.0
- Update social-auth-app-django from 5.4.1 to 5.4.2


### v13.4-mt (12 Jun 2024)

- Based on Kiwi TCMS v13.4
- Relicense this source code under GNU Affero General Public License v3 or later
- Prior versions are still licensed under GNU General Public License v3
- Support Mermaid.js syntax in Markdown fenced code blocks. Closes
  [Issue #3116](https://github.com/kiwitcms/kiwitcms/issues/3116)
- Update certbot from 2.10.0 to 2.11.0
- Update certbot-dns-* plugins from 2.10.0 to 2.11.0
- Update django-ses from 4.0.0 to 4.1.0
- Update dj-database-url from 2.1.0 to 2.2.0
- Update kiwitcms-github-app from 1.7.0 to 2.0.0
- Update kiwitcms-tenants from 2.8.3 to 3.0.0
- Update sentry-sdk from 2.2.0 to 2.5.1


### v13.3-mt (20 May 2024)

- Based on Kiwi TCMS v13.3
- Update kiwitcms-github-app from 1.6.0 to 1.7.0
- Update sentry-sdk from 2.0.1 to 2.2.0
- Preserve `/static/ca.crt` file inside the container


### v13.2-mt (04 May 2024)

- Update certbot from 2.9.0 to 2.10.0
- Upgrade certbot-dns-* plugins from 2.9.0 to 2.10.0
- Update django-python3-ldap from 0.15.5 to 0.15.6
- Update django-ses from 3.5.2 to 4.0.0
- Update kiwitcms-tenants from 2.6.0 to 2.8.3
- Update sentry-sdk from 1.40.5 to 2.0.1
- Update social-auth-app-django from 5.4.0 to 5.4.1
- Update documentation related to production deployments
- Add test for file uploads via browser UI


### v13.1.1-mt-20240302 (02 Mar 2024)

- Fix for 404 errors when uploading files caused by
  different default configuration between OpenResty and NGINX


### v13.1.1-mt (27 Feb 2024)

- Based on Kiwi TCMS v13.1.1
- Fix a bug introduced in v13.1


### v13.1-mt (26 Feb 2024)

- Based on Kiwi TCMS v13.1
- Replace NGINX with OpenResty with built-in support for Lua scripting
- Implement request limits configurable via environment variables
- Initial integration with Let's Encrypt. Closes
  [Issue #253](https://github.com/kiwitcms/enterprise/issues/253)

  **WARNINGS:**:
    - true
      [wildcard certificates](https://letsencrypt.org/docs/faq/#does-let-s-encrypt-issue-wildcard-certificates)
       are only possible via certbot's DNS plugins while current integration uses `--webroot`
    - you need to bind-mount `/etc/letsencrypt/` and `/Kiwi/ssl/` inside the container
      if you want the Let's Encrypt certificates to persist a restart

- Replace ``raven`` with ``sentry-sdk``
- Override ``HEALTHCHECK`` command
- Add more tests for container and http functionality


### v13.0-mt (17 Jan 2024)

- Based on Kiwi TCMS v13.0
- Update container runtime from Python 3.9 to Python 3.11
- Update django-ses from 3.5.0 to 3.5.2
- Update kiwitcms-github-app from 1.5.1 to 1.6.0
- Update kiwitcms-tenants from 2.5.2 to 2.6.0
- Update kiwitcms-trackers-integration from 0.6.0 to 0.7.0
- Update social-auth-kerberos from 0.2.4 to 0.3.0
- Start testing with upstream Postgres container image
- Assert that Personal API Tokens is listed in PLUGINS menu
- Adjust search path for images during test


### v12.7-mt (25 Nov 2023)

- Based on Kiwi TCMS v12.7
- Update kiwitcms-tenants from 2.5.1 to 2.5.2
- Update kiwitcms-trackers-integration from 0.5.0 to 0.6.0

    Provides functionality for personal API tokens. Accessible via
    PLUGINS -> Personal API tokens menu!

    WARNING: in order for users to be able to define personal API tokens
    for 3rd party bug-trackers they will need to be assigned permissions.

    Database administrators should consider granting the following
    permissions::

        tracker_integrations | api token | Can add api token
        tracker_integrations | api token | Can change api token
        tracker_integrations | api token | Can delete api token
        tracker_integrations | api token | Can view api token

    either individually per-user basis or via groups!

- Update python3-saml from 1.15.0 to 1.16.0
- Update social-auth-app-django from 5.2.0 to 5.4.0


### v12.6.1-mt (31 Aug 2023)

- Based on Kiwi TCMS v12.6.1
- Update dj-database-url from 2.0.0 to 2.1.0



### v12.5-mt (04 Jul 2023)

- Based on Kiwi TCMS v12.5
- Update django-python3-ldap from 0.15.4 to 0.15.5
- Install django-prometheus inside container
- Pin Selenium to 4.9.1 b/c of failures with 4.10.0


### v12.4-mt (06 Jun 2023)

- Based on Kiwi TCMS v12.4
- Update kiwitcms-trackers-integration from 0.4.0 to 0.5.0


### v12.3-mt (22 May 2023)

- Based on Kiwi TCMS v12.3
- Update dj-database-url from 1.3.0 to 2.0.0
- Update django-ses from 3.3.0 to 3.5.0
- Update kiwitcms-tenants from 2.5.0 to 2.5.1
- Explicitly set permissions to read-all
- Enable checkov linter


### v12.2-mt (23 Apr 2023)

- Based on Kiwi TCMS v12.2
- Update social-auth-app-django from 5.0.0 to 5.2.0


### v12.1-mt (29 Mar 2023)

- Based on Kiwi TCMS v12.1
- Update dj-database-url from 1.2.0 to 1.3.0
- Update kiwitcms-github-app from 1.4.1 to 1.5.1
- Update kiwitcms-trackers-integration from 0.3.0 to 0.4.0
- Add test for missing migrations


### v12.0-mt (15 Feb 2023)

- Based on Kiwi TCMS v12.0
- Update kiwitcms-github-app from 1.4.0 to 1.4.1
- Update kiwitcms-tenants from 2.4.0 to 2.5.0



### v11.7-mt (03 Jan 2023)

- Based on Kiwi TCMS v11.7
- Update dj-database-url from 1.0.0 to 1.2.0
- Update django-python3-ldap from 0.15.3 to 0.15.4
- Update django-ses from 3.2.2 to 3.3.0
- Update kiwitcms-tenants from 2.3.2 to 2.4.0 to
  allow customization of tenant logo in navigation
- Update python3-saml from 1.14.0 to 1.15.0
- Add CodeQL workflow for GitHub code scanning
- Adjust ldap commands for Ubuntu 22.04.1 during testing in CI



### v11.6-mt (08 Nov 2022)

- Based on Kiwi TCMS v11.6
- Update containers for RHEL 9, CentOS Stream 9 and Python 3.9
- Update actions/checkout from 2 to 3
- Update django-ses from 3.1.2 to 3.2.2
- Update kiwitcms-tenants from 2.3.1 to 2.3.2
- Update kiwitcms-trackers-integration from 0.2.0 to 0.3.0.
  Supports integration with OpenProject and Mantis BT. Closes
  [Issue #2203](<https://github.com/kiwitcms/kiwitcms/issues/2203>) and
  [Issue #879](<https://github.com/kiwitcms/kiwitcms/issues/879>)



### v11.5.1-mt (10 Sep 2022)

- Update kiwitcms-tenants from 2.3.0 to 2.3.1



### v11.5-mt (06 Sep 2022)

- Based on Kiwi TCMS v11.5
- Update django-python3-ldap from 0.15.2 to 0.15.3
- Update django-ses from 3.1.0 to 3.1.2
- Update kiwitcms-tenants from 2.1.1 to 2.3.0
- Update kiwitcms-github-app from 1.3.3 to 1.4.0



### v11.4-mt (03 Aug 2022)

- Based on Kiwi TCMS v11.4
- Update django-python3-ldap from 0.13.1 to 0.15.2
- Update django-ses from 3.0.1 to 3.1.0
- Update dj-database-url from 0.5.0 to 1.0.0
- Add more icons for extra GitHub login backends
- Add images for various Google login backends



### v11.3.1-mt (27 April 2022)

- Based on Kiwi TCMS v11.3
- Update kiwitcms-tenants from 2.1.0 to 2.1.1 to fix a bug in
  tenant groups admin page


### v11.3-mt (27 April 2022)

- Based on Kiwi TCMS v11.3
- Update django-ses from 2.6.0 to 3.0.1
- Update kiwitcms-tenants from 1.11.0 to 2.1.0 for
  tenant groups support


### v11.2-mt (09 March 2022)

- Based on Kiwi TCMS v11.2
- Update django-ses from 2.4.0 to 2.6.0
- Update python3-saml from 1.13.0 to 1.14.0
- Revert "Use django.contrib.staticfiles.storage from Django==3.2.12".
  Instead use the implementation from latest Django version. Closes
  [Issue #140](https://github.com/kiwitcms/enterprise/issues/140)
- Start building kiwitcms/enterprise on aarch64
- Add changelog check & docker release automation
- Add test for PSA login URLs on login page. References
  [Issue #83](https://github.com/kiwitcms/enterprise/issues/83)
- Add SAML & Azure AD logo images
- Update GitHub Actions
- Hard-code testing with Keycloak 16.1.1 to workaround significant differences
  with Keycloak v17 container


### v11.1-mt (02 February 2022)

- Based on Kiwi TCMS v11.1
- Update kiwitcms-github-app from 1.3.2 to 1.3.3
- Update django-ses from 2.3.1 to 2.4.0
- Update python3-saml from 1.12.0 to 1.13.0
- Workaround UnicodeDecodeError while building the docker image

### v11.0-mt (24 January 2022)

- Based on Kiwi TCMS v11.0
- Update kiwitcms-tenants from 1.8.0 to 1.11.0

### v10.5.1-mt (05 January 2022)

- Based on Kiwi TCMS v10.5
- Update django-python3-ldap from 0.13.0 to 0.13.1
- Update kiwitcms-github-app from 1.3.1 to 1.3.2

### v10.5-mt (25 November 2021)

- Based on Kiwi TCMS v10.5
- Update django-python3-ldap from 0.12.0 to 0.12.1
- Update django-ses from 2.3.0 to 2.3.1
- Update kiwitcms-tenants from 1.7.0 to 1.8.0


### v10.4.1-mt (05 October 2021)

- Update kiwitcms-github-app from 1.3.0 to 1.3.1


### v10.4-mt (04 October 2021)

- Based on Kiwi TCMS v10.4
- Update django-ses from 2.2.1 to 2.3.0
- Update python3-saml from 1.11.0 to 1.12.0
- Update social-auth-app-django from 4.0.0 to 5.0.0
- Use initial_setup during testing. Closes
  [Issue #88](https://github.com/kiwitcms/enterprise/issues/88)
- Fix new pylint issues and start using f-strings
- Test "ADMIN -> Users and Groups" menu redirect


### v10.3-mt (11 August 2021)

- Based on Kiwi TCMS v10.3
- Container image based on Red Hat Universal Base Image
- Update django-ses from 2.1.1 to 2.2.1
- Update python3-saml from 1.10.1 to 1.11.0
- Add GitLab login icon


### v10.2-mt (11 July 2021)

- Based on Kiwi TCMS v10.2
- Update django-ses from 2.0.0 to 2.1.1
- Update django-python3-ldap from 0.11.4 to 0.12.0
- Update documentation around initial config


### v10.1.1-mt (01 July 2021)

- Based on Kiwi TCMS v10.1
- Fix URL to Python Social Auth documentation
- Support read-only view on tenants for anonymous users. Contains a
  database migration to rename `on_trial` field to `publicly_readable`
- Document initial configuration. Site administrators should add the
  `tenants.change_tenant` permission to users/groups who are allowed
  to make their tenants publicly visible. Fixes
  [Issue #87](https://github.com/kiwitcms/enterprise/issues/87),
  References
  [Issue #88](https://github.com/kiwitcms/enterprise/issues/88)
- Document the build process. Fixes
  [Issue #89](https://github.com/kiwitcms/enterprise/issues/89)
- Verify support for Keycloak logins. Fixes
  [Issue #86](https://github.com/kiwitcms/enterprise/issues/86)
- Update kiwitcms-github-app from 1.2.4 to 1.3.0
- Update kiwitcms-tenants from 1.5.0 to 1.6.0


### v10.1-mt (18 May 2021)

- Based on Kiwi TCMS v10.1
- Container image built with Python 3.8
- Update kiwitcms-tenants from 1.4.3 to 1.4.4


### v10.0.1-mt (29 Apr 2021)

- Based on Kiwi TCMS v10.0
- Update django-ses from 1.0.3 to 2.0.0
- Add python3-saml to dependencies, needed by Python Social Auth SAML backend


### v10.0-mt (02 Mar 2021)

- Based on Kiwi TCMS v10.0
- Update kiwitcms-github-app from 1.2.2 to 1.2.4
- Update kiwitcms-tenants from 1.4.2 to 1.4.3
- Update django-python3-ldap from 0.11.3 to 0.11.4


### v9.0-mt (12 Jan 2021)

- Based on Kiwi TCMS v9.0
- Update kiwitcms-github-app from 1.2.1 to 1.2.2
- Update kiwitcms-tenants from 1.3.1 to 1.4.2


### v8.9-mt (07 Dec 2020)

- Based on Kiwi TCMS v8.9


### v8.8-mt (07 Nov 2020)

- Based on Kiwi TCMS v8.8
- Update kiwitcms-github-app from 1.2 to 1.2.1


### v8.7-mt (16 Sep 2020)

- Based on Kiwi TCMS v8.7
- Overrides for setting ``PUBLIC_VIEWS`` have been removed b/c this
  setting has been removed upstream
- Update django-ses from 1.0.2 to 1.0.3
- Update kiwitcms-github-app from 1.1 to 1.2
- Update kiwitcms-tenants from 1.2.1 to 1.3.1


### v8.6-mt (23 Aug 2020)

- Based on Kiwi TCMS v8.6


### v8.5.2-mt (06 Aug 2020)

- Update django-ses from 1.0.1 to 1.0.2
- Update kiwitcms-github-app from 1.0 to 1.1


### v8.5.1-mt (24 July 2020)

- Based on Kiwi TCMS v8.5
- Update kiwitcms-tenants from 1.2 to 1.2.1


### v8.5-mt (10 July 2020)

- Based on Kiwi TCMS v8.5
- Update django-ses from 0.8.14 to 1.0.1
- Update kiwitcms-tenants from 1.1.1 to 1.2
- Update social-auth-app-django from 3.4.0 to 4.0.0
- Start tagging non-Enterprise images of `kiwitcms/kiwitcms` - will be provided
  via separate private repository for enterprise customers


### v8.4-mt (03 June 2020)

- Based on Kiwi TCMS v8.4
- Update social-auth-app-django from 3.1.0 to 3.4.0
- Add django-python3-ldap add-on for LDAP logins


### v8.3-mt (27 Apr 2020)

- Convert into a proper Kiwi TCMS plugin before installing into docker image
- Update kiwitcms-tenants from 1.0.1 to 1.1.1
- Ship with kiwitcms-github-app plugin
- Add icon for kerberos login backend
- Add translation source strings
- Add ``tcms_settings_dir/`` like other plugins
- Make `enterprise.py` settings idempotent
- Update LICENSE to GPLv3
- Fix pyllint issues
- Add tests in CI
