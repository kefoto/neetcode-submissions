-- Write your query below
SELECT left_operand, 
operator, 
right_operand, 
CASE operator 
    WHEN '<' THEN ( lv.value < rv.value )
    WHEN '>' THEN ( lv.value > rv.value )
    WHEN '=' THEN ( lv.value = rv.value )
END AS value
FROM expressions e
JOIN variables lv ON lv.name = e.left_operand
JOIN variables rv ON rv.name = e.right_operand

