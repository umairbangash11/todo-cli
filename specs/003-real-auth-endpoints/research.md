# Research Findings: Password Truncation for Bcrypt 72-Byte Limit

## Decision: Implement consistent truncation of plaintext password to first 72 bytes before hashing
**Rationale:** The bcrypt algorithm has a hard limit of 72 bytes for password length. When passwords exceed this limit, they cause ValueError exceptions resulting in 500 server errors instead of proper client validation. Truncating to the first 72 bytes of UTF-8 encoded password ensures compatibility while preserving security for valid passwords.

**Technical Details:**
- Location: `backend/src/utils/auth.py` in `get_password_hash()` function
- Method: `password.encode('utf-8')[:72].decode('utf-8', errors='ignore')`
- Apply same truncation in `verify_password()` function for consistency
- This matches the approach already implemented but needs to be applied to both hashing and verification

## Decision: Apply truncation before password verification as well
**Rationale:** For consistency, if we truncate during hashing, we must also truncate during verification to ensure the same transformation is applied to both the stored and input passwords.

**Technical Details:**
- Location: `backend/src/utils/auth.py` in `verify_password()` function
- Method: Apply the same 72-byte truncation before calling `pwd_context.verify()`

## Decision: Keep existing validation as additional safeguard
**Rationale:** While truncation solves the immediate issue, having validation that rejects passwords >72 bytes provides better UX by giving users immediate feedback about password length requirements.

**Technical Details:**
- Location: `backend/src/utils/auth.py` in `validate_password_strength()` function
- Method: Check `len(password.encode('utf-8')) > 72` and return appropriate error message
- This provides immediate feedback rather than silently truncating

## Alternatives considered:
1. Keep current approach with only validation - Rejected because some passwords might slip through validation and cause server errors
2. Switch to a different hashing algorithm - Rejected because bcrypt is established standard and changing would require migration of existing hashes
3. Only truncate during hashing, not verification - Rejected because this would break password verification for long passwords
4. Implement both truncation and validation (recommended approach) - Accepted because it provides both robustness and good UX