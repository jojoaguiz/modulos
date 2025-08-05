from math import radians, sin, cos, tan
an=float(input('Digite o angulo que voce deseja: '))
seno=sin(radians(an))
print('O angulo tem o seno de {}'.format(seno))
cosseno=cos(radians(an))
print('O angulo tem o coseno de {}'.format(cosseno))
tan=tan(radians(an))
print('O angulo tem a tangente de {}'.format(tan))