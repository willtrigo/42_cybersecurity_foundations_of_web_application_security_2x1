# Deserialization Remote Code Execution (RCE) Payloads Documentation

## Vulnerability Analysis

- **Target Application**: Flask web application using Python pickle for deserialization
- **Vulnerability Type**: Insecure Deserialization → Remote Code Execution (RCE)
- **Attack Vector**: Application accepts base64 URL-safe encoded pickle objects and deserializes them without validation

## Successful Payloads

### 1. System Password File Access

```python
['cat', '/etc/passwd']
```
**Impact**: Exposes system accounts and configuration

### 2. Directory Listing

```python
['ls', '-la', '/']
```
**Impact**: Reveals filesystem structure and permissions

### 3. Current User Enumeration

```python
['whoami']
**Impact**: Confirms execution context of the vulnerable process
```

## Root Cause Analysis

### Unsafe Deserialization

```python
import pickle, base64

def vulnerable_load(data):
    decoded = base64.urlsafe_b64decode(data)
    obj = pickle.loads(decoded)   # ❌ Unsafe
    return obj
```

- No input validation
- Direct use of `pickle.loads()` on untrusted input
- No sandboxing or command restriction
- Payloads allow arbitrary code execution at deserialization time

## Attack Scenarios

### Scenario 1: Data Exfiltration

- Read sensitive system files (`/etc/passwd`, `/etc/shadow`)
- Dump environment variables
- Extract credentials from config files

### Scenario 2: Privilege Escalation

- Determine running user (`whoami`, `id`)
- Explore file system for SSH keys
- Identify misconfigured services

### Scenario 3: Persistent Access

- Deploy reverse shells
- Maintain backdoor via scheduled jobs or injected code

### Scenario 4: Cloud Environment Exploitation

- Exfiltrate cloud provider tokens from environment variables
- Access instance metadata services
- Move laterally within cloud infrastructure
