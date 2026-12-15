//! Verify the actual executable contract without introducing a server.

use std::process::Command;

#[test]
fn executable_describes_its_current_scope_and_exits_successfully() {
    let output = Command::new(env!("CARGO_BIN_EXE_telcomind-api"))
        .output()
        .expect("the compiled binary should run");

    assert!(output.status.success());
    assert!(output.stderr.is_empty());
    assert_eq!(
        String::from_utf8(output.stdout).expect("stdout should be UTF-8"),
        "TelcoMind backend foundation. REST API and inference are not implemented yet.\n"
    );
}
