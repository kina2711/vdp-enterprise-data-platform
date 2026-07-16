# Local Quickstart — WP-011 Repository Runtime Scaffold

## 1. Mục tiêu

Tài liệu này giúp người mới đi từ clean checkout đến trạng thái chạy được toàn bộ quality suite của WP-011. Quy trình hiện tại chỉ chuẩn bị Python workspace và kiểm tra repository/config; không khởi động Docker service, không sinh dữ liệu và không truy cập vùng dữ liệu tham khảo.

## 2. Prerequisite

| Công cụ | Bắt buộc | Vai trò | Kiểm tra |
|---|---|---|---|
| Git | Có | Source control | `git --version` |
| uv | Có | Cài Python và locked dependencies | `uv --version` |
| Task CLI | Có | Public command interface | `task --version` |
| Docker | Chưa | Chỉ cần từ WP-012 | `docker --version` |

Python hệ thống không cần là 3.12. `task setup` yêu cầu uv cài và sử dụng CPython 3.12 theo `.python-version` cùng `requires-python`.

### Cài Task CLI trên Windows

```powershell
winget install Task.Task
```

Đóng và mở lại terminal nếu `task --version` chưa nhận PATH. Có thể xem các phương án chính thức khác tại <https://taskfile.dev/docs/installation>.

## 3. Clean checkout flow

```powershell
git clone <repository-url>
Set-Location <thu-muc-clone>\vdp-data-pipeline

task setup
task validate
task lint
task typecheck
task test:unit
```

Kết quả mong đợi:

- `task setup`: uv đồng bộ đúng `uv.lock`; doctor báo các công cụ bắt buộc đạt.
- `task validate`: sáu repository/config checks đạt và sinh `.runtime/evidence/wp-011/test-report.json`.
- `task lint`: Ruff không có finding.
- `task typecheck`: mypy strict không có error.
- `task test:unit`: pytest pass và coverage không thấp hơn ngưỡng trong `pyproject.toml`.

Chạy toàn bộ bằng một command:

```powershell
task test
```

## 4. Bootstrap không có Task CLI

Task CLI vẫn là prerequisite để đạt R0-G2. Tuy nhiên, có thể chẩn đoán ban đầu bằng các command trực tiếp:

```powershell
uv python install 3.12
uv sync --locked
uv run python scripts/bootstrap/doctor.py
uv run python scripts/ci/validate_repository.py
uv run ruff check src scripts/bootstrap scripts/ci tests/unit/common tests/unit/scripts
uv run mypy src scripts/bootstrap scripts/ci tests/unit/common tests/unit/scripts
uv run pytest tests/unit -q
```

Đường chạy trực tiếp phục vụ bootstrap/troubleshooting, không thay thế acceptance `task validate` trên clean checkout.

## 5. Cấu hình local

Baseline chạy được mà không cần `.env`. Nếu cần override:

```powershell
Copy-Item .env.example .env
```

`.env` bị Git ignore. Repository không tự parse `.env`; hãy inject biến bằng terminal hoặc runtime tool được duyệt.

Ví dụ override không nhạy cảm trong phiên PowerShell hiện tại:

```powershell
$env:VDP_ENV = "local"
$env:VDP_LOG_LEVEL = "DEBUG"
uv run python scripts/ci/validate_repository.py
```

Xóa override khi kết thúc:

```powershell
Remove-Item Env:VDP_ENV -ErrorAction SilentlyContinue
Remove-Item Env:VDP_LOG_LEVEL -ErrorAction SilentlyContinue
```

### Secret reference

Không ghi secret vào `.env.example` hoặc YAML. Khi một runtime WP sau yêu cầu secret local:

```powershell
New-Item -ItemType Directory -Force .secrets | Out-Null
# Người dùng tự tạo value trong file ignored; không dùng value ví dụ từ tài liệu.
$env:VDP_MYSQL_PASSWORD_FILE = ".secrets/mysql_password"
```

Không dùng lệnh trên để kết nối dịch vụ thật trong WP-011. Direct secret env và `_FILE` cho cùng một key không được tồn tại đồng thời.

## 6. Config precedence

```text
typed defaults
  → config/default.yml
  → config/environments/<environment>.yml
  → allowlisted VDP_* environment variables
  → *_FILE secret references
  → allowlisted CLI overrides
```

Config schema canonical: `config/schemas/platform-config.schema.json`.

Loader sẽ fail-fast khi:

- environment không thuộc `local`, `ci`, `production-reference`;
- overlay nằm ngoài `config/`;
- có unknown key hoặc unknown `VDP_*` variable;
- type/enum/required field sai;
- `synthetic_only` khác `true`;
- secret file thiếu/rỗng;
- direct secret và `_FILE` xung đột.

## 7. Troubleshooting

### `task` không được nhận diện

```powershell
winget install Task.Task
Get-Command task
task --version
```

Mở terminal mới sau khi cài nếu PATH chưa refresh.

### uv đang dùng sai Python

```powershell
uv python install 3.12
uv python find 3.12
uv run python --version
```

Kết quả phải là Python 3.12.x. Không sửa `requires-python` để tận dụng Python cũ trên máy.

### Lockfile không đồng bộ

```powershell
uv lock --check
```

Nếu command fail sau khi dependency contract được thay đổi có chủ đích, chạy `uv lock`, review diff và chạy lại toàn bộ quality suite. Không sửa `uv.lock` bằng tay.

### Config validation fail

```powershell
uv run python scripts/ci/validate_repository.py
```

Đọc check ID bị fail. Không bypass schema và không thêm unknown key vào loader mà thiếu contract/test.

### Command `up`, `generate` hoặc `replay` fail

Đó là hành vi đúng ở WP-011. Command cho Work Package tương lai phải trả non-zero đến khi package sở hữu đạt DoR và được triển khai thật.

## 8. Teardown

WP-011 không khởi động service và không tạo persistent volume. Có thể xóa các artifact local tái sinh được:

```powershell
Remove-Item -Recurse -Force .runtime -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force .venv -ErrorAction SilentlyContinue
```

Hai đường dẫn trên nằm tại repository root và bị Git ignore. Không dùng wildcard hoặc path tính toán để xóa thư mục ngoài repository.

## 9. Tiêu chí local done

- `task validate`, `task lint`, `task typecheck`, `task test:unit` đều pass.
- `git diff --check` pass.
- Không có `.env`, `.secrets`, `.runtime`, `.venv` hoặc generated payload trong Git status.
- Không có dữ liệu thật, secret hay đường dẫn tuyệt đối của máy phát triển trong source/config/test.
- Không tuyên bố WP-011 `DONE` trước khi Project Owner phê duyệt R0-G2.
