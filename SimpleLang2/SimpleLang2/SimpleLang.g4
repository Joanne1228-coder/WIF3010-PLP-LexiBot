grammar SimpleLang;

// Entry point
prog: statement EOF;

statement: crud_statement 
         | mark_operation 
         | query_statement 
         | validation_statement;

// CRUD OPERATIONS
crud_statement: create_statement 
              | read_statement 
              | update_statement 
              | delete_statement;

create_statement: create_kw object_spec ('with' property_list)?;
create_kw: 'create' | 'add' | 'insert' | 'new';

read_statement: read_kw object_spec filter_clause? sort_clause?;
read_kw: 'show' | 'display' | 'list' | 'get' | 'find' | 'retrieve';

update_statement: update_kw object_spec filter_clause 'set' property_assignment_list;
update_kw: 'update' | 'modify' | 'change' | 'edit';

delete_statement: delete_kw object_spec filter_clause;
delete_kw: 'delete' | 'remove' | 'erase';

// OBJECT SPECIFICATION
object_spec: determiner? object_type object_ref?;
determiner: 'a' | 'an' | 'the' | 'all' | 'every' | 'each';
object_type: 'student' | 'mark' | 'grade' | 'score' | 'class' | 'subject' | 'test' | 'record';
object_ref: 'named' ID 
          | 'with' 'id' NUMBER
          | 'in' ID;

// MARK OPERATIONS
mark_operation: operation_statement;
operation_statement: operation_kw marks_target filter_clause? ('by' operand)?;
operation_kw: 'sum' | 'total' | 'calculate' 'total' 'of' | 'average' | 'mean' | 'compute' 'average' 
            | 'deduct' | 'subtract' | 'remove' 'from' | 'multiply' | 'times' | 'scale' 'by' | 'apply' 'bonus' 'of';

marks_target: 'marks' | 'grades' | 'scores' | 'the' 'marks' 'of' object_spec | object_spec '\'s' 'marks';

operand: NUMBER | percentage | VARIABLE;
percentage: NUMBER '%';

// QUERY OPERATIONS
query_statement: 'what' 'is' query_expr
               | 'how' 'many' object_type filter_clause?
               | 'which' object_type filter_clause?;

filter_clause: 'where' condition 
             | 'for' condition 
             | 'with' condition 
             | 'that' 'have' condition;

condition: simple_condition (logic_op simple_condition)*;
simple_condition: property comparison_op value
                | property 'between' value 'and' value
                | property 'in' '(' value_list ')'
                | property 'like' STRING;

logic_op: 'and' | 'or' | 'but' 'not';
comparison_op: 'is' | 'equals' | 'equal' 'to' | 'greater' 'than' | 'above' | 'more' 'than' 
             | 'less' 'than' | 'below' | 'under' | 'at' 'least' | 'minimum' 'of' 
             | 'at' 'most' | 'maximum' 'of' | 'not' 'equal' 'to' | 'different' 'from';

sort_clause: 'sorted' 'by' property sort_direction?;
sort_direction: 'ascending' | 'descending' | 'low' 'to' 'high' | 'high' 'to' 'low';

// VALIDATION
validation_statement: object_spec modal_verb constraint;
modal_verb: 'must' | 'should' | 'cannot' | 'may' 'not';
constraint: 'have' property comparison_op value
          | 'be' comparison_op value
          | 'contain' value
          | 'exist' 'in' object_ref;

// PROPERTIES & VALUES
property: 'name' | 'id' | 'mark' | 'score' | 'grade' | 'age' | 'class' | 'subject' | 'date' 
        | 'average' | 'total' | 'percentage' | ID;

property_list: property_assignment (',' property_assignment)*;
property_assignment: property '=' value;
property_assignment_list: property_assignment (',' property_assignment)*;

value: NUMBER | STRING | BOOLEAN | VARIABLE | expression;
value_list: value (',' value)*;

// ARITHMETIC EXPRESSIONS
expression: term (add_op term)*;
term: factor (mul_op factor)*;
factor: NUMBER | VARIABLE | '(' expression ')';

add_op: 'plus' | 'minus' | 'added' 'to' | 'subtracted' 'from';
mul_op: 'times' | 'multiplied' 'by' | 'divided' 'by' | 'over';

// ENHANCED EXPRESSIONS
arithmetic_phrase: value add_op value
                 | value mul_op value
                 | 'add' value 'to' value
                 | 'subtract' value 'from' value
                 | 'multiply' value 'by' value
                 | 'divide' value 'by' value;

query_expr: expression | arithmetic_phrase | aggregate_expr;

aggregate_expr: 'the' agg_func 'of' property filter_clause?;
agg_func: 'sum' | 'total' | 'average' | 'mean' | 'maximum' | 'minimum' | 'count';

// LEXICAL TOKENS
ID: LETTER (LETTER | DIGIT | '_')*;
VARIABLE: '$' ID;
NUMBER: DIGIT+ ('.' DIGIT+)?;
STRING: '"' (~'"')* '"' | '\'' (~'\'')* '\'';
BOOLEAN: 'true' | 'false' | 'yes' | 'no';

fragment LETTER: [a-zA-Z];
fragment DIGIT: [0-9];

WS: [ \t\r\n]+ -> skip;