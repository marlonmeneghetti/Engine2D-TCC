"""Efeitos sonoros e música. Se não houver dispositivo de áudio, os comandos são ignorados."""


class Audio:
    def __init__(self):
        self._pronto = None
        self._efeitos = {}

    def _garantir(self):
        if self._pronto is None:
            try:
                import pygame

                if not pygame.mixer.get_init():
                    pygame.mixer.init()
                self._pronto = True
            except Exception:
                self._pronto = False
        return self._pronto

    def tocar_efeito(self, caminho, volume=1.0):
        if not self._garantir():
            return
        import pygame

        if caminho not in self._efeitos:
            self._efeitos[caminho] = pygame.mixer.Sound(caminho)
        som = self._efeitos[caminho]
        som.set_volume(volume)
        som.play()

    def tocar_musica(self, caminho, repetir=True, volume=0.5):
        if not self._garantir():
            return
        import pygame

        pygame.mixer.music.load(caminho)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1 if repetir else 0)

    def parar_musica(self):
        if self._garantir():
            import pygame

            pygame.mixer.music.stop()
