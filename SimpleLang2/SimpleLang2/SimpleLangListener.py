# Generated from SimpleLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .SimpleLangParser import SimpleLangParser
else:
    from SimpleLangParser import SimpleLangParser

# This class defines a complete listener for a parse tree produced by SimpleLangParser.
class SimpleLangListener(ParseTreeListener):

    # Enter a parse tree produced by SimpleLangParser#prog.
    def enterProg(self, ctx:SimpleLangParser.ProgContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#prog.
    def exitProg(self, ctx:SimpleLangParser.ProgContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#statement.
    def enterStatement(self, ctx:SimpleLangParser.StatementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#statement.
    def exitStatement(self, ctx:SimpleLangParser.StatementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#crud_statement.
    def enterCrud_statement(self, ctx:SimpleLangParser.Crud_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#crud_statement.
    def exitCrud_statement(self, ctx:SimpleLangParser.Crud_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#create_statement.
    def enterCreate_statement(self, ctx:SimpleLangParser.Create_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#create_statement.
    def exitCreate_statement(self, ctx:SimpleLangParser.Create_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#create_kw.
    def enterCreate_kw(self, ctx:SimpleLangParser.Create_kwContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#create_kw.
    def exitCreate_kw(self, ctx:SimpleLangParser.Create_kwContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#read_statement.
    def enterRead_statement(self, ctx:SimpleLangParser.Read_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#read_statement.
    def exitRead_statement(self, ctx:SimpleLangParser.Read_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#read_kw.
    def enterRead_kw(self, ctx:SimpleLangParser.Read_kwContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#read_kw.
    def exitRead_kw(self, ctx:SimpleLangParser.Read_kwContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#update_statement.
    def enterUpdate_statement(self, ctx:SimpleLangParser.Update_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#update_statement.
    def exitUpdate_statement(self, ctx:SimpleLangParser.Update_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#update_kw.
    def enterUpdate_kw(self, ctx:SimpleLangParser.Update_kwContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#update_kw.
    def exitUpdate_kw(self, ctx:SimpleLangParser.Update_kwContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#delete_statement.
    def enterDelete_statement(self, ctx:SimpleLangParser.Delete_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#delete_statement.
    def exitDelete_statement(self, ctx:SimpleLangParser.Delete_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#delete_kw.
    def enterDelete_kw(self, ctx:SimpleLangParser.Delete_kwContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#delete_kw.
    def exitDelete_kw(self, ctx:SimpleLangParser.Delete_kwContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#object_spec.
    def enterObject_spec(self, ctx:SimpleLangParser.Object_specContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#object_spec.
    def exitObject_spec(self, ctx:SimpleLangParser.Object_specContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#determiner.
    def enterDeterminer(self, ctx:SimpleLangParser.DeterminerContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#determiner.
    def exitDeterminer(self, ctx:SimpleLangParser.DeterminerContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#object_type.
    def enterObject_type(self, ctx:SimpleLangParser.Object_typeContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#object_type.
    def exitObject_type(self, ctx:SimpleLangParser.Object_typeContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#object_ref.
    def enterObject_ref(self, ctx:SimpleLangParser.Object_refContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#object_ref.
    def exitObject_ref(self, ctx:SimpleLangParser.Object_refContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#mark_operation.
    def enterMark_operation(self, ctx:SimpleLangParser.Mark_operationContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#mark_operation.
    def exitMark_operation(self, ctx:SimpleLangParser.Mark_operationContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#operation_statement.
    def enterOperation_statement(self, ctx:SimpleLangParser.Operation_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#operation_statement.
    def exitOperation_statement(self, ctx:SimpleLangParser.Operation_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#operation_kw.
    def enterOperation_kw(self, ctx:SimpleLangParser.Operation_kwContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#operation_kw.
    def exitOperation_kw(self, ctx:SimpleLangParser.Operation_kwContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#marks_target.
    def enterMarks_target(self, ctx:SimpleLangParser.Marks_targetContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#marks_target.
    def exitMarks_target(self, ctx:SimpleLangParser.Marks_targetContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#operand.
    def enterOperand(self, ctx:SimpleLangParser.OperandContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#operand.
    def exitOperand(self, ctx:SimpleLangParser.OperandContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#percentage.
    def enterPercentage(self, ctx:SimpleLangParser.PercentageContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#percentage.
    def exitPercentage(self, ctx:SimpleLangParser.PercentageContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#query_statement.
    def enterQuery_statement(self, ctx:SimpleLangParser.Query_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#query_statement.
    def exitQuery_statement(self, ctx:SimpleLangParser.Query_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#filter_clause.
    def enterFilter_clause(self, ctx:SimpleLangParser.Filter_clauseContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#filter_clause.
    def exitFilter_clause(self, ctx:SimpleLangParser.Filter_clauseContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#condition.
    def enterCondition(self, ctx:SimpleLangParser.ConditionContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#condition.
    def exitCondition(self, ctx:SimpleLangParser.ConditionContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#simple_condition.
    def enterSimple_condition(self, ctx:SimpleLangParser.Simple_conditionContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#simple_condition.
    def exitSimple_condition(self, ctx:SimpleLangParser.Simple_conditionContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#logic_op.
    def enterLogic_op(self, ctx:SimpleLangParser.Logic_opContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#logic_op.
    def exitLogic_op(self, ctx:SimpleLangParser.Logic_opContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#comparison_op.
    def enterComparison_op(self, ctx:SimpleLangParser.Comparison_opContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#comparison_op.
    def exitComparison_op(self, ctx:SimpleLangParser.Comparison_opContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#sort_clause.
    def enterSort_clause(self, ctx:SimpleLangParser.Sort_clauseContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#sort_clause.
    def exitSort_clause(self, ctx:SimpleLangParser.Sort_clauseContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#sort_direction.
    def enterSort_direction(self, ctx:SimpleLangParser.Sort_directionContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#sort_direction.
    def exitSort_direction(self, ctx:SimpleLangParser.Sort_directionContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#validation_statement.
    def enterValidation_statement(self, ctx:SimpleLangParser.Validation_statementContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#validation_statement.
    def exitValidation_statement(self, ctx:SimpleLangParser.Validation_statementContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#modal_verb.
    def enterModal_verb(self, ctx:SimpleLangParser.Modal_verbContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#modal_verb.
    def exitModal_verb(self, ctx:SimpleLangParser.Modal_verbContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#constraint.
    def enterConstraint(self, ctx:SimpleLangParser.ConstraintContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#constraint.
    def exitConstraint(self, ctx:SimpleLangParser.ConstraintContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#property.
    def enterProperty(self, ctx:SimpleLangParser.PropertyContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#property.
    def exitProperty(self, ctx:SimpleLangParser.PropertyContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#property_list.
    def enterProperty_list(self, ctx:SimpleLangParser.Property_listContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#property_list.
    def exitProperty_list(self, ctx:SimpleLangParser.Property_listContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#property_assignment.
    def enterProperty_assignment(self, ctx:SimpleLangParser.Property_assignmentContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#property_assignment.
    def exitProperty_assignment(self, ctx:SimpleLangParser.Property_assignmentContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#property_assignment_list.
    def enterProperty_assignment_list(self, ctx:SimpleLangParser.Property_assignment_listContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#property_assignment_list.
    def exitProperty_assignment_list(self, ctx:SimpleLangParser.Property_assignment_listContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#value.
    def enterValue(self, ctx:SimpleLangParser.ValueContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#value.
    def exitValue(self, ctx:SimpleLangParser.ValueContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#value_list.
    def enterValue_list(self, ctx:SimpleLangParser.Value_listContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#value_list.
    def exitValue_list(self, ctx:SimpleLangParser.Value_listContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#expression.
    def enterExpression(self, ctx:SimpleLangParser.ExpressionContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#expression.
    def exitExpression(self, ctx:SimpleLangParser.ExpressionContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#term.
    def enterTerm(self, ctx:SimpleLangParser.TermContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#term.
    def exitTerm(self, ctx:SimpleLangParser.TermContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#factor.
    def enterFactor(self, ctx:SimpleLangParser.FactorContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#factor.
    def exitFactor(self, ctx:SimpleLangParser.FactorContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#add_op.
    def enterAdd_op(self, ctx:SimpleLangParser.Add_opContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#add_op.
    def exitAdd_op(self, ctx:SimpleLangParser.Add_opContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#mul_op.
    def enterMul_op(self, ctx:SimpleLangParser.Mul_opContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#mul_op.
    def exitMul_op(self, ctx:SimpleLangParser.Mul_opContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#arithmetic_phrase.
    def enterArithmetic_phrase(self, ctx:SimpleLangParser.Arithmetic_phraseContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#arithmetic_phrase.
    def exitArithmetic_phrase(self, ctx:SimpleLangParser.Arithmetic_phraseContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#query_expr.
    def enterQuery_expr(self, ctx:SimpleLangParser.Query_exprContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#query_expr.
    def exitQuery_expr(self, ctx:SimpleLangParser.Query_exprContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#aggregate_expr.
    def enterAggregate_expr(self, ctx:SimpleLangParser.Aggregate_exprContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#aggregate_expr.
    def exitAggregate_expr(self, ctx:SimpleLangParser.Aggregate_exprContext):
        pass


    # Enter a parse tree produced by SimpleLangParser#agg_func.
    def enterAgg_func(self, ctx:SimpleLangParser.Agg_funcContext):
        pass

    # Exit a parse tree produced by SimpleLangParser#agg_func.
    def exitAgg_func(self, ctx:SimpleLangParser.Agg_funcContext):
        pass



del SimpleLangParser