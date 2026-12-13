# M8-A6: EXE, 0x8001e018, nel callback di fine lettura dei modelli d'oggetto 0x8001dff8 (accodato da
# 0x8001dfd4 con 0x80013034): a0 = .mdl appena letto, v1 = record del ModelType ([a1]). Qui il gioco scrive
# il puntatore del .mdl nel record (+0x0c), prima della preparazione (0x8001de18). Passo 0: la 715 di Jungle
# Bash passa da qui e non da 0x80016e5c (sonda e monitor del record, evidenze m8/a6).
# Originale: sw a0, 12(v1) / lw s1, 0(s0). Diventa j alta_prepara con la prima istruzione nel delay slot;
# alta_prepara riesegue la seconda e torna a 0x8001e020.
.set noreorder
j     alta_prepara
sw    $a0, 12($v1)
