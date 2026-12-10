# M8-A2: ingresso di FrontEnd_CheckLeave (0x8008efd4, voce 991): j sfida_accendi al posto di j ripeti_hook,
# con nel delay slot la prima istruzione sostituita (addiu sp, sp, -24), come ripeti/hookCheckLeave.s di r1-fixed.
.set noreorder
j     sfida_accendi
addiu $sp, $sp, -24
