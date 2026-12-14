SELECT
    dbo.tbl_pay_Payments.CertificateNumber,
    dbo.tbl_pay_Payments.PaymentDate,
    dbo.tbl_pay_Payments.Activity,
    CONCAT(dbo.tbl_pay_Payments.FirstName, ' ', dbo.tbl_pay_Payments.LastName) AS EmployeeName,
    dbo.tbl_pay_Payments.EmployeeId,
    dbo.tbl_pay_Payments.OrderNumber,
    dbo.tbl_pay_Payments.Amount,
    dbo.tbl_pay_Refunds.RefundDate,
    dbo.tbl_pay_Refunds.RefundReason
FROM
    dbo.tbl_pay_Payments
    INNER JOIN dbo.tbl_pay_Refunds ON dbo.tbl_pay_Payments.ID = dbo.tbl_pay_Refunds.ID
WHERE
    dbo.tbl_pay_Refunds.RefundDate IS NOT Null
    AND dbo.tbl_pay_Refunds.RefundDate BETWEEN ? and ?;