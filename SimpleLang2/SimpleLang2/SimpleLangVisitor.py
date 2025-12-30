# Generated from SimpleLang.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .SimpleLangParser import SimpleLangParser
else:
    from SimpleLangParser import SimpleLangParser

# This class defines a complete generic visitor for a parse tree produced by SimpleLangParser.

class SimpleLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by SimpleLangParser#prog.
    def visitProg(self, ctx:SimpleLangParser.ProgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#statement.
    def visitStatement(self, ctx:SimpleLangParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#crud_statement.
    def visitCrud_statement(self, ctx:SimpleLangParser.Crud_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#create_statement.
    def visitCreate_statement(self, ctx:SimpleLangParser.Create_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#create_kw.
    def visitCreate_kw(self, ctx:SimpleLangParser.Create_kwContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#read_statement.
    def visitRead_statement(self, ctx:SimpleLangParser.Read_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#read_kw.
    def visitRead_kw(self, ctx:SimpleLangParser.Read_kwContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#update_statement.
    def visitUpdate_statement(self, ctx:SimpleLangParser.Update_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#update_kw.
    def visitUpdate_kw(self, ctx:SimpleLangParser.Update_kwContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#delete_statement.
    def visitDelete_statement(self, ctx:SimpleLangParser.Delete_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#delete_kw.
    def visitDelete_kw(self, ctx:SimpleLangParser.Delete_kwContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#object_spec.
    def visitObject_spec(self, ctx:SimpleLangParser.Object_specContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#determiner.
    def visitDeterminer(self, ctx:SimpleLangParser.DeterminerContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#object_type.
    def visitObject_type(self, ctx:SimpleLangParser.Object_typeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#object_ref.
    def visitObject_ref(self, ctx:SimpleLangParser.Object_refContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#mark_operation.
    def visitMark_operation(self, ctx:SimpleLangParser.Mark_operationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#operation_statement.
    def visitOperation_statement(self, ctx:SimpleLangParser.Operation_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#operation_kw.
    def visitOperation_kw(self, ctx:SimpleLangParser.Operation_kwContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#marks_target.
    def visitMarks_target(self, ctx:SimpleLangParser.Marks_targetContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#operand.
    def visitOperand(self, ctx:SimpleLangParser.OperandContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#percentage.
    def visitPercentage(self, ctx:SimpleLangParser.PercentageContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#query_statement.
    def visitQuery_statement(self, ctx:SimpleLangParser.Query_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#filter_clause.
    def visitFilter_clause(self, ctx:SimpleLangParser.Filter_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#condition.
    def visitCondition(self, ctx:SimpleLangParser.ConditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#simple_condition.
    def visitSimple_condition(self, ctx:SimpleLangParser.Simple_conditionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#logic_op.
    def visitLogic_op(self, ctx:SimpleLangParser.Logic_opContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#comparison_op.
    def visitComparison_op(self, ctx:SimpleLangParser.Comparison_opContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#sort_clause.
    def visitSort_clause(self, ctx:SimpleLangParser.Sort_clauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#sort_direction.
    def visitSort_direction(self, ctx:SimpleLangParser.Sort_directionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#validation_statement.
    def visitValidation_statement(self, ctx:SimpleLangParser.Validation_statementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#modal_verb.
    def visitModal_verb(self, ctx:SimpleLangParser.Modal_verbContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#constraint.
    def visitConstraint(self, ctx:SimpleLangParser.ConstraintContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#property.
    def visitProperty(self, ctx:SimpleLangParser.PropertyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#property_list.
    def visitProperty_list(self, ctx:SimpleLangParser.Property_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#property_assignment.
    def visitProperty_assignment(self, ctx:SimpleLangParser.Property_assignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#property_assignment_list.
    def visitProperty_assignment_list(self, ctx:SimpleLangParser.Property_assignment_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#value.
    def visitValue(self, ctx:SimpleLangParser.ValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#value_list.
    def visitValue_list(self, ctx:SimpleLangParser.Value_listContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#expression.
    def visitExpression(self, ctx:SimpleLangParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#term.
    def visitTerm(self, ctx:SimpleLangParser.TermContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#factor.
    def visitFactor(self, ctx:SimpleLangParser.FactorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#add_op.
    def visitAdd_op(self, ctx:SimpleLangParser.Add_opContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#mul_op.
    def visitMul_op(self, ctx:SimpleLangParser.Mul_opContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#arithmetic_phrase.
    def visitArithmetic_phrase(self, ctx:SimpleLangParser.Arithmetic_phraseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#query_expr.
    def visitQuery_expr(self, ctx:SimpleLangParser.Query_exprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#aggregate_expr.
    def visitAggregate_expr(self, ctx:SimpleLangParser.Aggregate_exprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by SimpleLangParser#agg_func.
    def visitAgg_func(self, ctx:SimpleLangParser.Agg_funcContext):
        return self.visitChildren(ctx)



del SimpleLangParser