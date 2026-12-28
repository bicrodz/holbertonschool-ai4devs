# AI Explanations of Complex Code

- **Codebase**: jQuery 1.12.4, folder `src/`
- **AI assistant**: Claude (Anthropic). It read each section and generated the explanations and improvements
- **Verification**: the results marked as **Checked** were confirmed by the AI by running `jquery@1.12.4` in Node.js with a simulated browser (jsdom)

| Section | File | Lines | What makes it complex |
|---|---|---|---|
| 1. `jQuery.extend()` | `src/core.js` | 123-190 | One function with several ways to call it, and recursion |
| 2. `jQuery.Callbacks()` | `src/callbacks.js` | 37-229 | Internal state shared by many small functions |
| 3. `jQuery.event.handlers()` | `src/event.js` | 508-559 | Nested loops over the HTML tree and the selectors |
| 4. `jQuery.ready()` | `src/core/ready.js` | 11-161 | Asynchronous code with three different browser paths |
| 5. `access()` | `src/core/access.js` | 7-61 | Seven parameters and variables that change their meaning |

## Section 1 – jQuery.extend()

- **Plain English**: Copies the properties of one or more objects into a target object. If the first argument is `true`, it makes a deep copy: when a value is another object or an array, it calls itself to copy the content too. If it receives only one object, it adds the properties to jQuery itself, which is how the library and its plugins add new methods.
- **Pattern**: Reads the `arguments` object by hand to decide how it was called, and uses recursion for the deep copy.
- **Issues**:
  - It does not block the key `__proto__`. A deep copy of untrusted JSON such as `{"__proto__": {"polluted": true}}` adds the property `polluted` to every object of the program (CVE-2019-11358). **Checked**
  - An object that contains itself causes `Maximum call stack size exceeded`. **Checked**
  - Arrays are merged by position, so `[1, 2, 3]` with `[9]` gives `[9, 2, 3]`, which can be a surprise. **Checked**
- **Improvements**:
  - Skip the key `__proto__` inside the loop. With that change the example no longer pollutes the objects. **Checked**
  - In modern code, use the spread operator for simple copies and `structuredClone()` for deep copies of data.
  - Separate "copy objects" and "add methods to jQuery" into two functions.

## Section 2 – jQuery.Callbacks()

- **Plain English**: Creates a list of functions that can be executed together. The behavior changes with four options: `once` (fire only one time), `memory` (a function added later runs immediately with the last values), `unique` (no repeated functions) and `stopOnFalse` (stop when a function returns `false`). `jQuery.Deferred`, the promise system of jQuery, is built on top of it.
- **Pattern**: Closure with private variables, similar to a small state machine. The public methods are returned in the object `self`.
- **Issues**:
  - Some variables have more than one type. `list` can be an array or an empty string that means "disabled", and `locked` can be `undefined`, a boolean or an array.
  - `add()` and `remove()` change `firingIndex` while the list may be running, which is hard to follow.
  - If a function throws an error, `firing` stays as `true` and the list does not run again (see Section 4).
  - An option with a typing error is accepted without a warning. **Checked**
- **Improvements**:
  - Use one variable with clear states: `idle`, `firing`, `locked` and `disabled`.
  - Reset `firing` in a `finally` block.
  - Throw an error or show a warning for unknown options.
  - Use native `Promise` in new code instead of `jQuery.Deferred`.

## Section 3 – jQuery.event.handlers()

- **Plain English**: Decides which functions must run when an event happens, and in which order. It starts at the element that received the event and goes up through its parents. At each level it checks if the element matches a selector registered with `.on("click", "li", ...)`. At the end it adds the functions connected directly to the element. For a click on a `<b>` inside a `<li>`, the order is `b`, `li` and then the direct function of the `<ul>`. **Checked**
- **Pattern**: Event delegation: one listener on the parent handles the events of its children, including those added later.
- **Issues**:
  - The array `matches` is used for two things at the same time: a list of functions and a cache of selectors.
  - The work grows with the depth of the HTML and the number of selectors, because every selector is tested at every level.
  - The main condition mixes the logic with exceptions for old versions of Firefox and Internet Explorer.
  - It uses `cur != this` with a loose comparison and turns off the linter to allow it.
- **Improvements**:
  - Use a separate `Map` for the cache of selectors.
  - Move the browser exceptions to a function with a clear name, such as `isIgnoredClick()`.
  - In modern code, `event.target.closest("li")` solves the most common cases.

## Section 4 – jQuery.ready()

- **Plain English**: Runs the functions registered with `$(document).ready()` when the HTML is ready. If the page already loaded, it runs them with `setTimeout`, never immediately. If not, it waits for `DOMContentLoaded`, with `load` as a backup. In old versions of Internet Explorer it tries to scroll the page every 50 ms, because that action fails until the HTML is ready.
- **Pattern**: Promise with feature detection: it asks what the browser supports and chooses one of three paths.
- **Issues**:
  - If one function throws an error, the functions registered after it do not run, not even those added later. **Checked**
  - The `doScroll` path only exists for browsers that are no longer used, and it has an empty `catch` that hides errors.
  - `jQuery.ready` is a function, a counter control and the owner of `ready.promise`, so the name means several things.
- **Improvements**:
  - Run each function inside its own `try/catch`, and report the error without stopping the others.
  - Remove the Internet Explorer path, which leaves only two cases.
  - In modern code, use `<script defer>` or `document.addEventListener("DOMContentLoaded", ...)`.

## Section 5 – access()

- **Plain English**: Internal helper that lets one method read and write values. With it, `.attr("id")` returns the value of the first element, `.attr("id", "x")` changes all the elements, and `.attr({a: 1, b: 2})` changes several attributes. It is used by `.attr()`, `.prop()`, `.css()`, `.html()`, `.text()`, `.width()`, `.scrollTop()` and similar methods.
- **Pattern**: One generic function with optional parameters that decides what to do from the type of its arguments.
- **Issues**:
  - It has seven parameters, and the last ones are flags. A call such as `access(elems, fn, i, value, true, emptyGet, raw)` is hard to understand.
  - `bulk` starts as a boolean and later stores a function, and `fn` is replaced or set to `null`.
  - The final result uses three nested conditions in one expression.
  - Reading returns only the first element but writing changes all of them, which is easy to forget.
- **Improvements**:
  - Divide it into `getValue()`, `setValue()` and `setMany()`.
  - Replace the flags with an object with named options.
  - Use guard clauses (`if` with an early `return`) instead of nested conditions.
  - Add tests for each way to call it before changing anything, because many public methods depend on it.

## Summary

| Section | Main risk | Priority |
|---|---|---|
| 1. `jQuery.extend()` | Security: prototype pollution | High |
| 4. `jQuery.ready()` | One error stops the other functions | High |
| 2. `jQuery.Callbacks()` | State that is hard to follow and gets blocked by an error | Medium |
| 5. `access()` | Hard to change without breaking public methods | Medium |
| 3. `jQuery.event.handlers()` | Readability and performance | Low |
