from pathlib import Path
import pytest
from rapoy_core.gateway import FileGateway
from rapoy_core.models import Operation


def test_read_write(registry, tmp_path):
    gateway = FileGateway(registry, tmp_path)
    gateway.write_text("dev", Path("hello.txt"), "hello")
    assert gateway.read_text("dev", Path("hello.txt")) == "hello"


@pytest.mark.parametrize("path", [
    Path("../outside.txt"), Path(".env"), Path(".env.production"),
    Path(".git/config"), Path(".ssh/id_rsa"),
])
def test_protected_paths(registry, tmp_path, path):
    gateway = FileGateway(registry, tmp_path)
    assert not gateway.authorize("dev", Operation.READ_FILE, path).allowed


def test_absolute_path_denied(registry, tmp_path):
    assert not FileGateway(registry, tmp_path).authorize(
        "dev", Operation.READ_FILE, tmp_path / "x"
    ).allowed


def test_ungranted_operation_denied(registry, tmp_path):
    assert not FileGateway(registry, tmp_path).authorize(
        "reviewer", Operation.WRITE_FILE, Path("x")
    ).allowed


def test_no_overwrite(registry, tmp_path):
    gateway = FileGateway(registry, tmp_path)
    gateway.write_text("dev", Path("x"), "one")
    with pytest.raises(FileExistsError):
        gateway.write_text("dev", Path("x"), "two")


def test_symlink_denied(registry, tmp_path):
    external = tmp_path.parent / (tmp_path.name + "-external")
    external.mkdir(exist_ok=True)
    link = tmp_path / "link"
    try:
        link.symlink_to(external, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Symlinks not available on this platform")
    assert not FileGateway(registry, tmp_path).authorize(
        "dev", Operation.READ_FILE, Path("link/secret.txt")
    ).allowed
