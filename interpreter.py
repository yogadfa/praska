var = {}
functions = {}

class BreakException(Exception):
    pass

class ContinueException(Exception):
    pass

def run(stmt):
    try:
        return evaluate(stmt)
    except BreakException:
        raise SyntaxError("'break' outside loop")
    except ContinueException:
        raise SyntaxError("'continue' outside loop")

def evaluate(node):
    tipe = node[0]

    if tipe == "NUMBER":
        return node[1]
    elif tipe == "UMINUS":
        value = node[1]

        return -evaluate(value)
    elif tipe == "PLUS":
        left, right = node[1], node[2]

        return evaluate(left) + evaluate(right)
    elif tipe == "MINUS":
        left, right = node[1], node[2]

        return evaluate(left) - evaluate(right)
    elif tipe == "TIMES":
        left, right = node[1], node[2]

        return evaluate(left) * evaluate(right)
    elif tipe == "DIVIDE":
        left, right = node[1], node[2]

        return evaluate(left) / evaluate(right)
    elif tipe == "EQUALEQUAL":
      left, right = node[1], node[2]

      return evaluate(left) == evaluate(right)
    elif tipe == "NOTEQUAL":
      left, right = node[1], node[2]

      return evaluate(left) != evaluate(right)
    elif tipe == "LESSTHAN":
      left, right = node[1], node[2]

      return evaluate(left) < evaluate(right)
    elif tipe == "GREATERTHAN":
      left, right = node[1], node[2]

      return evaluate(left) > evaluate(right)
    elif tipe == "LESSEQUAL":
      left, right = node[1], node[2]

      return evaluate(left) <= evaluate(right)
    elif tipe == "GREATEREQUAL":
      left, right = node[1], node[2]

      return evaluate(left) >= evaluate(right)
    elif tipe == "PLUSEQUAL":
        identifier, incrby = node[1], node[2]

        if identifier in var:
            var[identifier] += evaluate(incrby)
        else:
            raise SyntaxError(f"Undefined identifier '{identifier}'" )
    elif tipe == "MINUSEQUAL":
        identifier, incrby = node[1], node[2]

        if identifier in var:
            var[identifier] -= evaluate(incrby)
        else:
            raise SyntaxError(f"Undefined identifier '{identifier}'")
    elif tipe == "IF":
      condition= node[1]
      block = node[2]
      node4 = node[3]

      if condition != None:
         condition = evaluate(condition)
      else:
         condition = True

      if condition == True:
        value = []
        for stmt in block:
          value.append(evaluate(stmt))
        return value
      else:
        if node4 == None:
            pass
        elif node4[0] == "IF":
            return evaluate(node4)
        else:
            value = []
            for stmt in node4:
                value.append(evaluate(stmt))
            return value
    elif tipe == "FOR":
        init, cond, incr, block = node[1], node[2], node[3], node[4]

        if init != None:
            init = evaluate(init)

        if cond == None or evaluate(cond):
           value = []
           try:
            while cond == None or evaluate(cond):
               try:
                for stmt in block:
                  value.append(evaluate(stmt))
               except ContinueException:
                pass
                
               if incr != None:
                  evaluate(incr)
            return value
           except BreakException:
            pass

    elif tipe == "WHILE":
        cond, block = node[1], node[2]
        
        if cond == None or evaluate(cond):
            value = []
            try:
              while cond == None or evaluate(cond):
                try:
                 for stmt in block:
                     value.append(evaluate(stmt))
                except ContinueException:
                    pass
              return value
            except BreakException:
                pass
        
    elif tipe == "VARIABEL":
        name, value = node[1], node[2]
        var[name] = evaluate(value)
    elif tipe == "IDENTIFIER":
        nilai = node[1]

        if nilai in var:
            return var[nilai]
        else:
            raise SyntaxError(f"Undefined identifier '{identifier}'")
    elif tipe == "STRING":
        value = node[1]

        return value
    elif tipe == "PRINT":
        value = node[1]
        if value != None:
            print(evaluate(value), end = "")
        else:
            print(end = "")
    elif tipe == "PRINTLN":
        value = node[1]
        if value != None:
            print(evaluate(value))
        else:
            print()
    elif tipe == "BREAK":
        raise BreakException()
    elif tipe == "CONTINUE":
        raise ContinueException()
    elif tipe == "DEF":
        name = node[1]
        params = node[2]
        block = node[3]

        functions[name] = (params,block)
    else:
        raise SyntaxError(f"Unknown node type '{tipe}'")
