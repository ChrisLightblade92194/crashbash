# M8-A2, solo mod di prova: ripeti/ripeti.s di r1-fixed legge e scrive skin_scelta (skin/skin.s). La mod non ha
# le skin, quindi skin_scelta è una parola a zero nella sede di skin/skin.s (CdReadBreak, mai chiamata).
.global skin_scelta
skin_scelta:
    .word 0
