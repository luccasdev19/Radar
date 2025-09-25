velocidade = 65
local_carro = 100

VOL_MAX = 60
LOC_RADAR = 100
LOC_RANGER = 1

Carro_pass_radar1 = velocidade > LOC_RADAR 
passou_pela_área = local_carro >= (LOC_RADAR - LOC_RANGER) and \
local_carro <= (LOC_RADAR + LOC_RANGER)
veiculo_passou = Carro_pass_radar1 and passou_pela_área

if Carro_pass_radar1 : 
    print (f' O carro passou tranquilamente pelo randar! ')

if passou_pela_área : 
    print (f' O carro passou dentro da área do radar. ') 

if veiculo_passou : 
    print (f"Foi aplicado multa no carro")



