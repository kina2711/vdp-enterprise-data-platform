# Tiêu chuẩn Logging

## 1. Structured event

JSON stdout fields: timestamp UTC, level, service/environment/version, event name, message template, correlation/run/task/job/contract/model/publish IDs, data interval/watermark summary, result/error class, duration, retry count. Human message không thay structured fields.

## 2. Prohibited content

Secrets/tokens/passwords/connection strings; direct phone/email/customer/employee/booking/order IDs; raw payload/row/query literals with data; full environment dump; stack locals; biometric/voucher codes. Use tokenized/bounded locator and logical secret/asset ID.

## 3. Levels

`DEBUG` local bounded; `INFO` lifecycle/state; `WARN` recoverable/approaching SLO; `ERROR` failed operation requiring action; `CRITICAL` security/data corruption/systemic outage. Business invalid row không log mỗi row—aggregate + quarantine metric.

## 4. Correlation

Propagate trace/correlation/run IDs across Airflow → ingestion → Kafka/Connect → dbt → reconciliation → publish/BI where feasible. Kafka message header cannot contain PII. Source offset/watermark allowed only low-cardinality/log context, not Prometheus label.

## 5. Retention/backend

Baseline Docker logging with rotation/size bounds and CI artifact redaction; no unbounded local files. Loki activated only when multi-service search/MTTR benefit is proven. Audit logs separate retention/access from debug logs.

## 6. Error handling

Log once at ownership boundary, include error class/root cause chain without secret, retry decision, affected asset/window and runbook. Avoid same exception at five layers producing alert storm.

## 7. Validation

Schema validation, redaction unit tests, sample invalid synthetic event, cardinality/volume limits, rotation, crash stack trace inspection, CI log artifact scan and audit/log separation tests.

