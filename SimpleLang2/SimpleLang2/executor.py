"""
SimpleLang Executor - In-memory implementation of CRUD operations
"""
from antlr4 import *
from SimpleLangParser import SimpleLangParser
from SimpleLangVisitor import SimpleLangVisitor
import re

class InMemoryDatabase:
    """Simple in-memory database for storing objects"""
    def __init__(self):
        self.tables = {
            'student': [],
            'mark': [],
            'grade': [],
            'score': [],
            'class': [],
            'subject': [],
            'test': [],
            'record': []
        }
        self.next_id = 1
    
    def create(self, obj_type, properties):
        """Create a new object"""
        obj = {'_id': self.next_id, '_type': obj_type}
        obj.update(properties)
        self.tables[obj_type].append(obj)
        self.next_id += 1
        return obj
    
    def read(self, obj_type, filter_fn=None, sort_by=None, sort_desc=False):
        """Read objects with optional filtering and sorting"""
        objects = self.tables.get(obj_type, [])
        
        if filter_fn:
            objects = [obj for obj in objects if filter_fn(obj)]
        
        if sort_by:
            objects = sorted(objects, key=lambda x: x.get(sort_by, 0), reverse=sort_desc)
        
        return objects
    
    def update(self, obj_type, filter_fn, updates):
        """Update objects matching filter"""
        count = 0
        for obj in self.tables.get(obj_type, []):
            if filter_fn(obj):
                obj.update(updates)
                count += 1
        return count
    
    def delete(self, obj_type, filter_fn):
        """Delete objects matching filter"""
        original_count = len(self.tables[obj_type])
        self.tables[obj_type] = [obj for obj in self.tables[obj_type] if not filter_fn(obj)]
        return original_count - len(self.tables[obj_type])
    
    def count(self, obj_type, filter_fn=None):
        """Count objects"""
        objects = self.tables.get(obj_type, [])
        if filter_fn:
            objects = [obj for obj in objects if filter_fn(obj)]
        return len(objects)
    
    def aggregate(self, obj_type, field, agg_type, filter_fn=None):
        """Perform aggregation"""
        objects = self.tables.get(obj_type, [])
        if filter_fn:
            objects = [obj for obj in objects if filter_fn(obj)]
        
        values = [obj.get(field, 0) for obj in objects if field in obj]
        
        if not values:
            return 0
        
        if agg_type in ['sum', 'total']:
            return sum(values)
        elif agg_type in ['average', 'mean']:
            return sum(values) / len(values)
        elif agg_type in ['maximum', 'max']:
            return max(values)
        elif agg_type in ['minimum', 'min']:
            return min(values)
        elif agg_type == 'count':
            return len(values)
        
        return 0


class SimpleLangExecutor(SimpleLangVisitor):
    """Visitor that executes SimpleLang commands"""
    
    def __init__(self, db):
        self.db = db
        self.result = None
        self.current_obj_type = None
        self.current_properties = {}
        self.current_filter = None
        self.current_sort_by = None
        self.current_sort_desc = False
    
    def visitProg(self, ctx):
        """Visit program entry point"""
        return self.visit(ctx.statement())
    
    def visitCreate_statement(self, ctx):
        """Handle CREATE operations"""
        obj_spec = ctx.object_spec()
        obj_type = obj_spec.object_type().getText()
        
        properties = {}
        
        # Extract object reference (name or id)
        if obj_spec.object_ref():
            obj_ref = obj_spec.object_ref()
            if obj_ref.ID():
                properties['name'] = obj_ref.ID().getText()
            elif obj_ref.NUMBER():
                properties['id'] = int(obj_ref.NUMBER().getText())
        
        # Extract additional properties
        if ctx.property_list():
            properties.update(self.visit(ctx.property_list()))
        
        obj = self.db.create(obj_type, properties)
        self.result = f"✓ Created {obj_type}: {obj}"
        return self.result
    
    def visitRead_statement(self, ctx):
        """Handle READ operations"""
        obj_spec = ctx.object_spec()
        obj_type = obj_spec.object_type().getText()
        
        filter_fn = None
        if ctx.filter_clause():
            filter_fn = self.visit(ctx.filter_clause())
        
        sort_by = None
        sort_desc = False
        if ctx.sort_clause():
            sort_by, sort_desc = self.visit(ctx.sort_clause())
        
        objects = self.db.read(obj_type, filter_fn, sort_by, sort_desc)
        
        if objects:
            self.result = f"✓ Found {len(objects)} {obj_type}(s):\n"
            for obj in objects:
                self.result += f"  {obj}\n"
        else:
            self.result = f"✓ No {obj_type}s found"
        
        return self.result
    
    def visitUpdate_statement(self, ctx):
        """Handle UPDATE operations"""
        obj_spec = ctx.object_spec()
        obj_type = obj_spec.object_type().getText()
        
        filter_fn = self.visit(ctx.filter_clause())
        updates = self.visit(ctx.property_assignment_list())
        
        count = self.db.update(obj_type, filter_fn, updates)
        self.result = f"✓ Updated {count} {obj_type}(s)"
        return self.result
    
    def visitDelete_statement(self, ctx):
        """Handle DELETE operations"""
        obj_spec = ctx.object_spec()
        obj_type = obj_spec.object_type().getText()
        
        filter_fn = self.visit(ctx.filter_clause())
        count = self.db.delete(obj_type, filter_fn)
        
        self.result = f"✓ Deleted {count} {obj_type}(s)"
        return self.result
    
    def visitQuery_statement(self, ctx):
        """Handle QUERY operations"""
        if ctx.getText().startswith('what'):
            # Arithmetic query
            result = self.visit(ctx.query_expr())
            self.result = f"✓ Result: {result}"
        elif ctx.getText().startswith('howmany'):
            # Count query
            obj_type = ctx.object_type().getText()
            filter_fn = None
            if ctx.filter_clause():
                filter_fn = self.visit(ctx.filter_clause())
            count = self.db.count(obj_type, filter_fn)
            self.result = f"✓ Count: {count} {obj_type}(s)"
        elif ctx.getText().startswith('which'):
            # Which query (similar to read)
            obj_type = ctx.object_type().getText()
            filter_fn = None
            if ctx.filter_clause():
                filter_fn = self.visit(ctx.filter_clause())
            objects = self.db.read(obj_type, filter_fn)
            if objects:
                self.result = f"✓ Found {len(objects)} {obj_type}(s):\n"
                for obj in objects:
                    self.result += f"  {obj}\n"
            else:
                self.result = f"✓ No {obj_type}s found"
        
        return self.result
    
    def visitQuery_expr(self, ctx):
        """Evaluate query expressions"""
        if ctx.expression():
            return self.visit(ctx.expression())
        elif ctx.arithmetic_phrase():
            return self.visit(ctx.arithmetic_phrase())
        elif ctx.aggregate_expr():
            return self.visit(ctx.aggregate_expr())
        return 0
    
    def visitExpression(self, ctx):
        """Evaluate arithmetic expressions"""
        result = self.visit(ctx.term(0))
        for i in range(1, len(ctx.term())):
            op = ctx.add_op(i-1).getText()
            term_val = self.visit(ctx.term(i))
            if 'plus' in op or 'added' in op:
                result += term_val
            elif 'minus' in op or 'subtracted' in op:
                result -= term_val
        return result
    
    def visitTerm(self, ctx):
        """Evaluate terms in expressions"""
        result = self.visit(ctx.factor(0))
        for i in range(1, len(ctx.factor())):
            op = ctx.mul_op(i-1).getText()
            factor_val = self.visit(ctx.factor(i))
            if 'times' in op or 'multiplied' in op:
                result *= factor_val
            elif 'divided' in op or 'over' in op:
                result /= factor_val if factor_val != 0 else 1
        return result
    
    def visitFactor(self, ctx):
        """Evaluate factors"""
        if ctx.NUMBER():
            return float(ctx.NUMBER().getText())
        elif ctx.expression():
            return self.visit(ctx.expression())
        return 0
    
    def visitAggregate_expr(self, ctx):
        """Handle aggregate expressions"""
        agg_func = ctx.agg_func().getText()
        
        # Get property name correctly
        if ctx.property_():
            prop_ctx = ctx.property_()
            if prop_ctx.ID():
                prop = prop_ctx.ID().getText()
            else:
                prop = prop_ctx.getText()
        else:
            return 0
        
        # Assume we're aggregating over all object types or need context
        # For simplicity, try 'student' first
        filter_fn = None
        if ctx.filter_clause():
            filter_fn = self.visit(ctx.filter_clause())
        
        # Try to find which table has this property
        for obj_type in ['student', 'record', 'mark', 'grade', 'score']:
            result = self.db.aggregate(obj_type, prop, agg_func, filter_fn)
            if result != 0:
                return result
        
        return 0
    
    def visitFilter_clause(self, ctx):
        """Build filter function from condition"""
        condition = self.visit(ctx.condition())
        return condition
    
    def visitCondition(self, ctx):
        """Build compound condition"""
        conditions = [self.visit(sc) for sc in ctx.simple_condition()]
        
        if len(conditions) == 1:
            return conditions[0]
        
        # Combine with AND/OR logic
        def combined_filter(obj):
            result = conditions[0](obj)
            for i in range(1, len(conditions)):
                logic_op = ctx.logic_op(i-1).getText() if i > 0 else 'and'
                if 'and' in logic_op:
                    result = result and conditions[i](obj)
                elif 'or' in logic_op:
                    result = result or conditions[i](obj)
            return result
        
        return combined_filter
    
    def visitSimple_condition(self, ctx):
        """Build simple condition filter"""
        # Get property name correctly
        if ctx.property_():
            prop_ctx = ctx.property_()
            # Get the actual property name - check if it's a keyword or ID
            if prop_ctx.ID():
                prop = prop_ctx.ID().getText()
            else:
                prop = prop_ctx.getText()
        else:
            return lambda obj: True
        
        comp_op = ctx.comparison_op().getText()
        
        if ctx.value():
            val = self.visit(ctx.value(0))
            
            def filter_fn(obj):
                obj_val = obj.get(prop)
                if obj_val is None:
                    return False
                
                if 'is' in comp_op or 'equals' in comp_op or 'equalto' in comp_op:
                    return obj_val == val
                elif 'greater' in comp_op or 'above' in comp_op or 'more' in comp_op:
                    return obj_val > val
                elif 'less' in comp_op or 'below' in comp_op or 'under' in comp_op:
                    return obj_val < val
                elif 'atleast' in comp_op or 'minimum' in comp_op:
                    return obj_val >= val
                elif 'atmost' in comp_op or 'maximum' in comp_op:
                    return obj_val <= val
                elif 'notequal' in comp_op or 'different' in comp_op:
                    return obj_val != val
                
                return False
            
            return filter_fn
        
        # Default: always true
        return lambda obj: True
    
    def visitSort_clause(self, ctx):
        """Extract sort information"""
        # Get property name correctly
        if ctx.property_():
            prop_ctx = ctx.property_()
            if prop_ctx.ID():
                sort_by = prop_ctx.ID().getText()
            else:
                sort_by = prop_ctx.getText()
        else:
            sort_by = 'name'  # default
        
        sort_desc = False
        if ctx.sort_direction():
            direction = ctx.sort_direction().getText()
            if 'descending' in direction or 'hightolow' in direction:
                sort_desc = True
        
        return sort_by, sort_desc
    
    def visitProperty_list(self, ctx):
        """Extract property assignments"""
        properties = {}
        for assignment in ctx.property_assignment():
            prop, val = self.visit(assignment)
            properties[prop] = val
        return properties
    
    def visitProperty_assignment_list(self, ctx):
        """Extract property assignments for updates"""
        properties = {}
        for assignment in ctx.property_assignment():
            prop, val = self.visit(assignment)
            properties[prop] = val
        return properties
    
    def visitProperty_assignment(self, ctx):
        """Extract single property assignment"""
        # Get property name correctly
        if ctx.property_():
            prop_ctx = ctx.property_()
            if prop_ctx.ID():
                prop = prop_ctx.ID().getText()
            else:
                prop = prop_ctx.getText()
        else:
            prop = 'unknown'
        
        val = self.visit(ctx.value())
        return prop, val
    
    def visitValue(self, ctx):
        """Extract value"""
        if ctx.NUMBER():
            num_str = ctx.NUMBER().getText()
            return int(num_str) if '.' not in num_str else float(num_str)
        elif ctx.STRING():
            return ctx.STRING().getText().strip('"\'')
        elif ctx.BOOLEAN():
            return ctx.BOOLEAN().getText() in ['true', 'yes']
        elif ctx.expression():
            return self.visit(ctx.expression())
        return None
