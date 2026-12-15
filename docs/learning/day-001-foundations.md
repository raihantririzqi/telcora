# Day 001: foundations, not a trained model

## Why this structure exists

A `src/` layout helps test the installed package rather than accidentally importing
files from the working directory. `pyproject.toml` declares Python metadata and
dependency constraints; a genuine `uv.lock` records an actual resolution. `.venv`
is a local isolated environment, not source. Cargo.toml declares the Rust package;
Cargo.lock records its resolution. A lockfile must be generated, not invented.

Ruff checks Python patterns and formatting, Pytest exercises behavior, rustfmt
formats Rust, and Clippy catches suspicious Rust code. CI reruns selected checks on
a clean runner. A workflow definition does not prove it ran. A green smoke test
shows packaging/startup works; it does not prove future ML accuracy or readiness.

## Today's Rust program

`fn main()` is the executable entrypoint. `println!` is a macro printing a string
literal; the semicolon ends the statement. The binary exits instead of opening a
server. An integration test invokes the actual binary and checks its exit/output.
There is no useful reason to introduce a fake service layer or library on Day 001.

## Vocabulary map for later days

| Rust idea | Plain-language explanation | Scheduled practice |
| --- | --- | --- |
| Ownership | One owner controls a value's lifetime; moving transfers ownership | 076 |
| Borrowing/references | `&T` borrows shared access, `&mut T` exclusive mutable access | 076 |
| Lifetimes | Compiler relationships ensuring references do not outlive values | 076–077 |
| Struct | A named record with typed fields | 077 |
| Enum/pattern matching | One of several explicit variants, handled with `match` | 077 |
| Trait/generics | Shared behavior and reusable code over constrained types | 077 |
| Result/Option | Explicit success/error and present/absent values | 077 |
| Error handling | Propagate `Result` using `?`; translate errors at boundaries | 077–080 |
| Async/await | Suspend work while waiting; not automatically parallel execution | 078 |
| Concurrency | Coordinate tasks; bound blocking inference outside async workers | 078, 083 |
| Memory safety | Compiler prevents many invalid accesses in safe Rust | Throughout Rust work |

JavaScript, PHP, and Dart commonly rely on runtime-managed memory. Rust checks
ownership/borrowing at compile time; moving a String is not the same as copying a
JavaScript reference. This is a comparison, not a claim those languages are unsafe.
Detailed executable exercises wait until their requested learning day.

## Separation of training and inference

Python learns parameters from training data; Rust will apply frozen parameters to
validated requests. Re-fitting a scaler in Rust changes the model's input meaning.
ONNX support and numerical parity must be demonstrated, not assumed.

## Questions for in-chat review

1. How do a dependency manifest, lockfile, and virtual environment differ?
2. Why does the Python smoke test import the installed package without changing sys.path?
3. What do Ruff, Pytest, rustfmt, Clippy, and CI each verify—and not verify?
4. How does ownership differ from copying a reference in JavaScript, PHP, or Dart?
5. Why separate training from inference, and what would go wrong if serving re-fits preprocessing?

Discuss these questions in chat; answers are not stored in this repository. Understanding
or mastery is not inferred until the learner explains the concepts.
