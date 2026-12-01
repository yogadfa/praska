boolean = ("LESSTHAN", "GREATERTHAN", "EQUALEQUAL", "NOTEQUAL", "LESSEQUAL", "GREATEREQUAL")

def parse_assignment(token, pos):
    if pos+1 < len(token) and token[pos+1][0] in ("EQUAL","MINUSEQUAL","PLUSEQUAL") and token[pos][0] == "IDENTIFIER":
        tipe = token[pos+1][0]
        identifier = token[pos][1]
        pos += 2

        value, pos = parse_addition(token, pos)
        if tipe == "EQUAL":
            result = ("VARIABEL", identifier, value)

            return (result, pos)
        elif tipe == "PLUSEQUAL":
            result = ("PLUSEQUAL", identifier, value)

            return (result, pos)
        elif tipe == "MINUSEQUAL":
            result = ("MINUSEQUAL", identifier, value)

            return (result, pos)
    else:
        value, pos = parse_addition(token,pos)

        return (value, pos)

def parse_primary(token, pos):
    if pos >= len(token):
        raise SyntaxError("Unexpected end of input")
    tipe, nilai = token[pos]

    if pos+1 < len(token) and token[pos+1][0] == "EQUAL" and tipe != "IDENTIFIER":
        raise SyntaxError(f"Cannot assign to a {tipe}")
    
    if tipe == "NUMBER":
        pos += 1
        
        return ((tipe,int(nilai)), pos)
    elif tipe == "LPAREN":
        if pos+1 < len(token) and token[pos +1][0] == "RPAREN":
            pos += 2
            
            return (None, pos)
             
        pos += 1
        value, pos = parse_addition(token, pos)
        
        if pos < len(token) and token[pos][0] == "RPAREN":
            pos += 1
            
            return value,pos
        else:
            raise SyntaxError("Expected ')'")
    elif tipe == "SEMICOLON":
        pos += 1
        
        return (tipe, nilai),pos
    elif tipe == "IDENTIFIER":
        pos += 1
        
        return ((tipe,nilai), pos)
    elif tipe in ("PLUSEQUAL","MINUSEQUAL"):
        if tipe == "PLUSEQUAL":
            pos += 1
            return (tipe,nilai),pos
        elif tipe == "MINUSEQUAL":
            pos += 1
            return (tipe,nilai),pos
        else:
            raise SyntaxError(f"Expected a type, got {tipe}")
    elif tipe == "STRING":
        pos += 1
        return (tipe, nilai), pos
    else:
        raise SyntaxError(f"Unexpected token, got {tipe}")

def parse_unary(token, pos):
    if pos >= len(token):
        raise SyntaxError("Unexpected end of input")
    
    if token[pos][0] == "MINUS":
        pos += 1
        
        primary, pos = parse_primary(token, pos)
        value = ("UMINUS",primary)

        return value, pos
    else:
        value, pos = parse_primary(token, pos)
        
        return (value, pos)


def parse_multiplication(token, pos):
    left, pos = parse_unary(token, pos)

    while pos < len(token) and token[pos][0] in ("TIMES", "DIVIDE"):
        op_type, op_val = token[pos]  
        pos += 1
        right, pos = parse_unary(token, pos)
        left = (op_type, left, right)

    return (left, pos)

def parse_addition(token, pos):
    left, pos = parse_multiplication(token, pos)
        
    while pos < len(token) and token[pos][0] in ("PLUS","MINUS"):
        op_type, op_val = token[pos]
        pos += 1
        right, pos = parse_multiplication(token, pos)
        left = (op_type, left, right)

    return (left, pos)

def statement(token,pos):
    if token[pos][0] == "IF":
        return parse_if(token, pos)
    elif token[pos][0] == "FOR":
        return parse_for(token, pos)
    elif token[pos][0] == "WHILE":
        return parse_while(token, pos)
    elif token[pos][0] == "PRINT":
        return parse_print(token, pos)
    elif token[pos][0] == "PRINTLN":
        return parse_println(token, pos)
    elif token[pos][0] == "BREAK":
        return parse_break(token,pos)
    elif token[pos][0] == "CONTINUE":
        return parse_continue(token, pos)
    elif token[pos][0] == "DEF":
        return parse_def(token, pos)
    else:
        return parse_assignment(token,pos)

def parse_block(token,pos):
    statements = []
    if token[pos][0] == "LBRACE":
        pos += 1
        
        while pos < len(token) and token[pos][0] != "RBRACE":
            stmt, pos = statement(token,pos)
            statements.append(stmt)
    else:
        raise SyntaxError("Expected '{'")

    if pos < len(token) and token[pos][0] == "RBRACE":
        pos +=1
        return statements, pos
    else:
        raise SyntaxError("Expected '}'")

def parse_if(token,pos):
    pos += 1

    if token[pos][0] == "LPAREN":
        pos += 1
        if token[pos][0] == "RPAREN":
            comparison_value = None
        else:
            comparison_value, pos = parse_comparison(token,pos)
        
        if pos < len(token) and token[pos][0] == "RPAREN":
            pos += 1

            if pos < len(token) and token[pos][0] == "LBRACE":
                block_value, pos= parse_block(token, pos)
            else:
                raise SyntaxError("Expected '{' after IF")
        else:
            raise SyntaxError("Expected ')' after IF")
        if pos < len(token) and token[pos][0] == "ELIF":
            elif_node, pos = parse_if(token, pos)
            
            return(("IF",comparison_value,block_value,elif_node),pos)
        elif pos < len(token) and token[pos][0] == "ELSE":
            pos += 1
            else_node, pos = parse_block(token, pos)
            return(("IF",comparison_value,block_value,else_node), pos)
        else:
            return (("IF",comparison_value,block_value,None), pos)
    else:
        raise SyntaxError("Expected '(' after IF")

def parse_for(token, pos):
    pos += 1
    
    if pos < len(token) and token[pos][0] == "LPAREN":
        pos += 1
        if pos < len(token) and token[pos][0] != "SEMICOLON":
          init, pos = parse_assignment(token,pos)
          pos += 1
        else:
            init = None
            pos += 1
            
        if pos < len(token) and token[pos][0] != "SEMICOLON":
            cond, pos= parse_comparison(token, pos)
            pos += 1
        else:
            cond = None
            pos += 1
            

        if pos < len(token) and token[pos][0] != "RPAREN":
            incr, pos = parse_assignment(token, pos)
            if pos < len(token) and token[pos][0] == "RPAREN":
                pos += 1
            else:
                raise SyntaxError("Expected ')' after FOR")
        else:
            incr = None
            pos += 1

        block, pos = parse_block(token, pos)
    else:
        raise SyntaxError("Expected '(' after FOR")
        
    return ("FOR", init, cond, incr, block), pos

def parse_while(token, pos):
    pos += 1

    if pos < len(token) and token[pos][0] == "LPAREN":
        pos += 1

        if token[pos][0] != "RPAREN":
             cond, pos = parse_comparison(token, pos)
        else:
             cond = None
        
        if pos < len(token) and token[pos][0] == "RPAREN":
            pos += 1
            block, pos = parse_block(token, pos)

            return ("WHILE", cond, block), pos
        else:
            raise SyntaxError("Expected ')' after WHILE")
    else:
        raise SyntaxError("Expected '(' after WHILE")
        

def parse_comparison(token, pos):
    left, pos = parse_addition(token,pos)

    while pos < len(token) and token[pos][0] in boolean:
        bool_type = token[pos][0]
        pos += 1
        right, pos = parse_addition(token,pos)
        left = (bool_type, left, right)
    return left, pos

def parse_print(token, pos):
    pos += 1

    if pos < len(token) and token[pos][0] == "LPAREN":
        value, pos = parse_assignment(token, pos)

        return ("PRINT", value), pos
    else:
        raise SyntaxError("Expected '(' after PRINT")

def parse_println(token, pos):
    pos += 1

    if pos < len(token) and token[pos][0] == "LPAREN":
        value, pos = parse_assignment(token, pos)

        return ("PRINTLN", value), pos
    else:
         raise SyntaxError("Expected '(' after PRINTLN")

def parse_break(token, pos):
    pos += 1
    return ("BREAK","break"),pos

def parse_continue(token, pos):
    pos += 1
    return ("CONTINUE","continue"),pos

def parse_def(token, pos):
    pos += 1
    if pos < len(token) and token[pos][0] == "IDENTIFIER":
        name = token[pos][1]
        pos += 1
        if pos < len(token) and token[pos][0] == "LPAREN":
            pos += 1
            params = []

            if token[pos][0] != "RPAREN":
                while True:
                    if pos < len(token) and token[pos][0] == "IDENTIFIER":
                        params.append(token[pos][1])
                        pos += 1
                        if pos < len(token) and token[pos][0] == "COMMA":
                            pos += 1
                        else:
                            break
                    else:
                        raise SyntaxError("")
                if pos < len(token) and token[pos][0] == "RPAREN":
                    pos +=1
                    if pos < len(token) and token[pos][0] == "LBRACE":
                        block, pos = parse_block(token, pos)
                    else:
                        raise SyntaxError("Expected '{' after if")
                else:
                    raise SyntaxError("Expected ')' after def")
        else:
            raise SyntaxError("Expected '(' after if")
        return(("DEF", name, params, block), pos)
    else:
        raise SyntaxError("Expected identifier after def")
