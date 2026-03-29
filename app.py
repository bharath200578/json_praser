import sys

def l(inpt):
    token=[]
    for i in inpt:
        if i in [' ','\n','\t']:
            continue
        elif i =='{':
            token.append('left')
        elif i =='}':
            token.append('right')
        else:
            return None
    return token
def p(token):
    if token is None:
        return False
    if len(token)!=2:
        return False
    if token[0]!='left':
        return False
    if token[1]!='right':
        return False
    return True

def main():
    if len(sys.argv)!=2:
        print('Invalid json')
        sys.exit(1)
    with open(sys.argv[1],'r') as file:
        inpt=file.read()
    token=l(inpt)
    val=p(token)
    if val==True:
        print('valid json')
        sys.exit(0)
    else:
        print('Invalid json')
        sys.exit(1)

if __name__=="__main__":
    main()