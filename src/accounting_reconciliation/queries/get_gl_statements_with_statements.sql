SELECT
    gl_statement.reconciliation_id,
    gl_statement.statement_id,
    statements.start_date,
    statements.end_date,
    statements.fee,
    gl_statement.statement_total,
    statements.date
FROM
    gl_statement
    INNER JOIN Statements ON dbo.gl_statement.statement_id = dbo.statements.statement_id
WHERE
    reconciliation_id = ?;