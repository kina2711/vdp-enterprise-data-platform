# VDP Enterprise Data Platform

VDP Enterprise Data Platform là một hệ thống dữ liệu **greenfield được thiết kế và xây dựng độc lập** cho mục đích học tập, nghiên cứu và portfolio. Dự án sử dụng tài liệu nghiệp vụ cùng cấu trúc hệ thống tham khảo để hiểu domain và nhận diện anti-pattern; không phải dự án migration, replacement, successor, cutover hoặc đập đi xây lại một hệ thống đang vận hành.

Toàn bộ dữ liệu runtime, test, demo và dashboard của repository phải là dữ liệu giả lập được sinh độc lập. Dữ liệu thật trong vùng tài liệu tham khảo không được copy, import, biến đổi thành fixture hoặc sử dụng để chạy hệ thống.

## 1. Trạng thái hiện tại

Repository đang ở Release Wave R0 — Execution Control.

| Thành phần | Trạng thái |
|---|---|
| Phase 1–10 documentation baseline | Đã được phê duyệt |
| WP-010 Execution Governance | Hoàn thành, R0-G1 đã phê duyệt |
| WP-011 Repository Runtime Scaffold | Hoàn thành; R0-G2 đã phê duyệt |
| Docker Compose và service runtime | Chưa triển khai — thuộc WP-012 trở đi |
| Synthetic data generator | Chưa triển khai — thuộc WP-021 trở đi |
| CDC, lakehouse, dbt, Airflow và BI runtime | Chưa triển khai |

Vì vậy, repository hiện chưa được tuyên bố production-ready. Mỗi capability chỉ được công nhận sau khi implementation, automated evidence và quality gate tương ứng hoàn tất.

## 2. Mục tiêu kiến trúc

Kiến trúc mục tiêu là modular monorepo với luồng dữ liệu dự kiến:

```mermaid
flowchart LR
    SRC["Synthetic OLTP / APIs / governed files"]
    CDC["Batch ingestion / CDC"]
    RAW["Immutable raw and Bronze"]
    SILVER["Iceberg Silver"]
    GOLD["dbt Core / Gold marts"]
    SEM["Governed semantic contracts"]
    BI["Superset / Power BI optional"]
    ML["AI/ML curated zone"]

    SRC --> CDC --> RAW --> SILVER --> GOLD --> SEM --> BI
    GOLD --> ML
```

Đây là target architecture, không phải mô tả các component đã chạy. Các lựa chọn Kafka, Debezium, Iceberg, Trino, Airflow, Superset và Power BI chỉ được kích hoạt theo ADR, Work Package và bằng chứng POC đã duyệt.

## 3. Những gì WP-011 cung cấp

- CPython 3.12 workspace được quản lý bằng uv và khóa bằng `uv.lock`.
- `Taskfile.yml` làm giao diện command thống nhất cho Windows và Linux/container.
- Typed configuration với JSON Schema, Pydantic, environment overlay và fail-fast validation.
- Secret reference qua file; exception và summary không để lộ secret value.
- Repository validator TST-001 chỉ kiểm tra allowlist trong repository mới, không quét vùng dữ liệu tham khảo.
- Ruff, mypy, pytest và coverage làm quality baseline.
- Command thuộc Work Package tương lai chủ động trả lỗi, không giả vờ đã hỗ trợ.

## 4. Quickstart WP-011

### Prerequisite

- Git.
- uv.
- Task CLI.
- Windows PowerShell hoặc shell tương thích.
- Docker chỉ là kiểm tra tùy chọn ở WP-011; chưa có service để khởi động.

Trên Windows có thể cài Task CLI bằng:

```powershell
winget install Task.Task
```

### Bootstrap và kiểm tra

```powershell
Set-Location C:\duong-dan-cua-ban\vdp-data-pipeline
task setup
task validate
task lint
task typecheck
task test:unit
```

Hoặc chạy toàn bộ quality suite:

```powershell
task test
```

Không cần tạo `.env` để chạy baseline. Khi cần override local, sao chép `.env.example` thành `.env`; file `.env` bị Git ignore. Application không tự động đọc `.env`, vì vậy runtime sau này phải inject biến môi trường bằng cơ chế được phê duyệt.

Hướng dẫn đầy đủ và troubleshooting nằm tại [Local Quickstart](docs/development/local-quickstart.md).

## 5. Configuration contract

Thứ tự ưu tiên từ thấp đến cao:

1. Typed defaults trong code.
2. `config/default.yml`.
3. `config/environments/<environment>.yml` hoặc `VDP_CONFIG_FILE`.
4. Biến môi trường `VDP_*` được allowlist.
5. Secret file qua biến hậu tố `_FILE`.
6. CLI override được allowlist.

Các environment được hỗ trợ: `local`, `ci`, `production-reference`. `production-reference` chỉ là logical contract, không phải cấu hình production đã được triển khai.

Unknown key, sai kiểu, thiếu file, secret trực tiếp xung đột với `_FILE`, tắt `synthetic_only` hoặc trỏ config overlay ra ngoài `config/` đều bị từ chối.

## 6. Public commands

| Command | Trạng thái | Mục đích |
|---|---|---|
| `task doctor` | Có hiệu lực | Kiểm tra read-only toolchain |
| `task setup` | Có hiệu lực | Cài Python 3.12 và locked dependencies |
| `task validate` | Có hiệu lực | Chạy TST-001 và tạo report đã redact |
| `task lint` | Có hiệu lực | Ruff static lint |
| `task typecheck` | Có hiệu lực | mypy strict |
| `task test:unit` | Có hiệu lực | pytest và coverage |
| `task test` | Có hiệu lực | Chạy quality suite WP-011 |
| `task up/down/reset` | Bị khóa | Chờ WP-012 đạt DoR |
| `task generate` | Bị khóa | Chờ WP-021 đạt DoR |
| `task replay` | Bị khóa | Chờ WP-032 đạt DoR |

Command bị khóa trả exit code khác 0 và nêu Work Package sở hữu. Chúng không thực hiện side effect.

## 7. An toàn dữ liệu và bảo mật

- Không commit `.env`, `.secrets/`, credential, certificate private key hoặc runtime volume.
- Không commit generated rows, database dump, Kafka payload, Parquet/Avro/ORC, Tableau extract hoặc Power BI binary.
- Không log business payload, row data, token, password hoặc authorization header.
- Không tham chiếu đường dẫn tuyệt đối của máy phát triển trong source/config/test.
- Test WP-011 chỉ dùng temporary file do test tự tạo; không chứa bản ghi nghiệp vụ.

## 8. Cấu trúc hiện có

```text
config/                     # Non-secret defaults, overlays, logging và JSON Schema
docs/                       # Tài liệu kiến trúc, nghiệp vụ, roadmap, vận hành
scripts/bootstrap/          # Read-only doctor và deferred-command guard
scripts/ci/                 # Repository/config validator TST-001
src/vdp_common/             # Bounded configuration primitives
tests/unit/                 # Unit tests; không sử dụng dữ liệu thật
Taskfile.yml                # Public command interface
pyproject.toml / uv.lock    # Python workspace và dependency lock
```

Các module trong planned tree chỉ được tạo khi Work Package tương ứng đạt DoR; repository không sử dụng `.gitkeep` để dựng cây thư mục giả.

## 9. Evidence và giới hạn

Evidence cục bộ của WP-011 được ghi dưới `.runtime/evidence/wp-011/` và không commit. Gate review chỉ ghi summary, command, commit và kết quả đã được redact.

Giới hạn hiện tại:

- Chưa có Compose runtime hoặc kiểm thử stateful service.
- Chưa có synthetic source schema/generator.
- Chưa có CDC, Bronze/Silver/Gold, semantic runtime hoặc dashboard implementation.
- Chưa kiểm chứng HA, production capacity, backup/restore hay disaster recovery.
- Các metric còn owner-blocked không được coi là certified.

## 10. Tài liệu chính

- [Roadmap triển khai](docs/implementation-plan/README.md)
- [Kiến trúc tổng thể](docs/architecture/README.md)
- [Project structure](docs/project-structure/README.md)
- [Execution handbook](docs/program/execution-handbook.md)
- [WP-011 status](docs/program/status/WP-011.md)

## 11. License

License và NOTICE sẽ được hoàn thiện trước public release sau khi audit dependency, tài sản và phạm vi tài liệu. Chưa được suy diễn quyền tái phân phối từ repository khi chưa có license file chính thức.
