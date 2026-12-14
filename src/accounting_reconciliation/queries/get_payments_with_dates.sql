SELECT
    CertificateNumber,
    PaymentDate,
    Activity,
    CONCAT(FirstName, ' ', LastName) AS EmployeeName,
    EmployeeId,
    OrderNumber,
    Amount,
    PaymentNotes
FROM
    dbo.tbl_pay_Payments
WHERE
    PaymentDate BETWEEN ? AND ?;