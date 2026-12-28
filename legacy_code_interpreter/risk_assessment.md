# Risk Assessment - jQuery 1.12.4

This assessment covers a website that still uses jQuery 1.12.4. It is based on `codebase_overview.md` and `ai_explanations.md`. It was prepared with AI assistance (Claude), which also ran the checks.

## Severity Levels
- **High**: it can affect the security of the users or stop the page from working
- **Medium**: it makes changes and updates slow or dangerous
- **Low**: it makes the code harder to read or debug

## Risk Table

| # | Risk | Severity | Notes |
|---|---|---|---|
| 1 | XSS with untrusted HTML | High | `htmlPrefilter` changes the HTML before inserting it (`src/manipulation.js`, line 289). CVE-2020-11022 and CVE-2020-11023 |
| 2 | Prototype pollution | High | A deep copy with `jQuery.extend()` accepts the key `__proto__` (`src/core.js`, line 123). CVE-2019-11358 |
| 3 | Remote code executed by Ajax | High | A script received from another domain runs automatically (`src/ajax/script.js`, line 17). CVE-2015-9251 |
| 4 | No security updates | High | The last release of the 1.x branch was in May 2016, so risks 1, 2 and 3 will not be fixed |
| 5 | One error stops the page setup | High | If a `ready()` function fails, the ones registered after it never run (`src/core/ready.js`) |
| 6 | Tight coupling | Medium | Six modules depend on the internal function `access()`, so a small change affects many public methods |
| 7 | Incompatible changes when updating | Medium | Plugins and code written for 1.x can fail with version 3 or 4 |
| 8 | Old build and test tools | Medium | Grunt 0.4.5, RequireJS 2.1.17 and QUnit 1.17.1 may not work on a current version of Node.js |
| 9 | Code for old browsers | Low | 25 of the 95 source files mention Internet Explorer 6 to 9. It adds size and extra paths to understand |
| 10 | Hidden errors | Low | There are 7 empty `catch` blocks, so some failures leave no message |

The CVEs of risks 1 to 3 are usually rated as medium. They are High here because risk 4 means that no official fix will arrive for this branch.

## Evidence

| Risk | How it was checked | Result |
|---|---|---|
| 1 | The same HTML inserted with the browser and with `.html()` | The browser created no image. jQuery created one, which an attacker can use to run code (CVE-2020-11022) |
| 2 | Deep copy of `{"__proto__": {"polluted": true}}` | Every object received the property `polluted` |
| 5 | A `ready()` function with an error, and two more registered after it | The other two never ran |
| 6, 9 and 10 | Search in the source files | 6 modules, 25 files and 7 blocks |

Risks 1, 2 and 5 were tested in Node.js with a simulated browser (jsdom). CVE-2020-11023 and CVE-2015-9251 were not reproduced. They are included because the public reports cover this version.

## Priorities

1. **Now**: do not pass untrusted data to `.html()`, `.append()` or `jQuery.extend(true, ...)`, and always set `dataType` in Ajax requests to other domains.
2. **Next**: write tests for the parts of the website that use jQuery, so the update can be verified (risks 5, 6 and 7).
3. **Then**: update to a supported version of jQuery, using the jQuery Migrate plugin to find incompatible code. This solves risks 1 to 4.
4. **Later**: remove the code that depends on old browsers, or replace jQuery with native features where it is simple (risks 8, 9 and 10).
