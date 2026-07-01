 ImplementationRules

NoORMs—donotuseSQLAlchemy.WriterawSQL.
Parameterizedqueriesonly—neverusePythonstringformattinginsideSQL.
ForeignkeysmustbeON—explicitlysetPRAGMA foreign_keys = ON.
StoreamountsasREAL(float),notINTEGER.
HashpasswordswithWerkzeug
Date format: YYYY-MM-DD

 Acceptance Criteria

Database file is created on app startup.
 Both tables exist with correct schema and constraints.
 Demo user exists with a properly hashed password.
 8 sample expenses exist spread across categories.
 Running seed again does NOT create duplicate records.
 App starts without errors.
 Foreign key enforcement is working.
 All queries use parameterized SQL.