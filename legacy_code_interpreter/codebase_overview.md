# Codebase Overview - jQuery 1.12.4

jQuery is a JavaScript library that makes it easier to select and change HTML elements, handle events, create animations and send Ajax requests. Version 1.12.4 is the last release of the 1.x branch, the one that still supports Internet Explorer 6, 7 and 8.

- **Repository**: https://github.com/jquery/jquery/tree/1.12.4
- **License**: MIT

## Age
- **First release**: jQuery 1.0, on August 26, 2006
- **Analyzed version**: 1.12.4, on May 20, 2016. It was the last update of the 1.x branch
- **Current version**: the project is still active and has reached version 4, but 1.x no longer receives fixes

## Size

| Measured part | Files | Total lines | Lines of code | Comments |
|---|---|---|---|---|
| `dist/jquery.js` (final library) | 1 | 11,008 | 7,078 | 1,857 |
| `src/` (source modules) | 95 | 9,494 | 6,323 | 1,452 |

- The final file is bigger than `src/` because it includes Sizzle, the selector engine.
- The largest modules are `event.js` (1,134 lines), `ajax.js` (842), `effects.js` (640), `manipulation.js` (585) and `css.js` (563).
- Measured with `cloc` 2.12 and `wc -l` on the npm package `jquery@1.12.4`.

## Main Dependencies

| Dependency | Version | Used for |
|---|---|---|
| Runtime packages | None | The library works alone in the browser |
| Sizzle | 2.2.1 | Selector engine, included inside the final file |
| Grunt | 0.4.5 | Build tasks |
| RequireJS | 2.1.17 | Joins the source modules into one file |
| QUnit | 1.17.1 | Tests |
| Sinon | 1.12.2 | Fake timers and requests for the tests |
| jsdom | 5.6.1 | Browser simulation in Node.js |

It also depends on old browser features such as `attachEvent`, `ActiveXObject` and `execScript`, which only exist in old versions of Internet Explorer.

## Known Issues and Pain Points

### Security
The 1.x branch was abandoned before these vulnerabilities were fixed, so version 1.12.4 has all of them:

| Vulnerability | Problem | Fixed in |
|---|---|---|
| CVE-2015-9251 | Cross-site scripting (XSS) with cross-domain Ajax requests | 3.0.0 |
| CVE-2019-11358 | Prototype pollution in `jQuery.extend` with a deep copy | 3.4.0 |
| CVE-2020-11022 | XSS when untrusted HTML is passed to methods such as `.html()` | 3.5.0 |
| CVE-2020-11023 | XSS with untrusted HTML that contains `<option>` elements | 3.5.0 |

### Maintenance
- **No updates since 2016**: new bugs and vulnerabilities are not fixed by the project
- **Code for browsers that are no longer used**: 25 of the 95 source files mention Internet Explorer 6 to 9
- **Modules connected to each other**: the modules share the same `jQuery` object, so a change in one of them can affect the others
- **Old build tools**: the versions of Grunt, RequireJS and QUnit are from the same period and may not work on a current version of Node.js
- **Tests not included in the package**: the npm package only has the code, so the tests must be taken from the GitHub repository

### Migration
- Many plugins and websites were written for the 1.x behavior, so an update to version 3 or 4 can break them
- Modern browsers already include features that replace a large part of the library, such as `querySelectorAll`, `classList`, `addEventListener` and `fetch`

## Sources
- jQuery history: https://jquery.com/history/
- Package data: https://www.npmjs.com/package/jquery/v/1.12.4
- Vulnerabilities: https://security-tracker.debian.org/tracker/jquery
