from manim import *

class Exercicio37(Scene):
    def construct(self):
        titulo = Text("Exercício 37 - Bandeira do Brasil", font_size=34)
        titulo.to_edge(UP)
        self.play(Write(titulo))

        # Figura da bandeira
        retangulo = Rectangle(width=5.6, height=3.92, color=GREEN, fill_opacity=0.45)
        losango = Polygon(
            UP * 1.55,
            RIGHT * 2.35,
            DOWN * 1.55,
            LEFT * 2.35,
            color=YELLOW,
            fill_opacity=0.7
        )
        circulo = Circle(radius=0.9, color=BLUE, fill_opacity=0.75)

        bandeira = VGroup(retangulo, losango, circulo).shift(LEFT * 3)

        self.play(Create(retangulo))
        self.play(Create(losango))
        self.play(Create(circulo))
        self.wait(1)

        # Medidas
        medida1 = MathTex(r"2m = 200cm", font_size=32)
        medida2 = MathTex(r"1{,}40m = 140cm", font_size=32)
        medida3 = MathTex(r"17cm", font_size=32)
        medida4 = MathTex(r"r = 35cm", font_size=32)

        medidas = VGroup(medida1, medida2, medida3, medida4).arrange(DOWN, aligned_edge=LEFT)
        medidas.to_edge(RIGHT).shift(UP * 0.8)

        self.play(Write(medida1))
        self.play(Write(medida2))
        self.play(Write(medida3))
        self.play(Write(medida4))
        self.wait(2)

        self.play(FadeOut(medidas))

        # Área total
        t1 = Text("Área total do retângulo", font_size=30).to_edge(RIGHT).shift(UP * 2)

        area_ret = VGroup(
            MathTex(r"A_R = 200 \cdot 140", font_size=32),
            MathTex(r"A_R = 28000cm^2", font_size=32)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(t1, DOWN)

        self.play(Write(t1))
        self.play(Write(area_ret[0]))
        self.play(Write(area_ret[1]))
        self.wait(2)

        self.play(FadeOut(t1), FadeOut(area_ret))

        # Área do losango
        t2 = Text("Área do losango amarelo", font_size=30).to_edge(RIGHT).shift(UP * 2)

        area_los = VGroup(
            MathTex(r"D = 200 - 17 - 17 = 166cm", font_size=30),
            MathTex(r"d = 140 - 17 - 17 = 106cm", font_size=30),
            MathTex(r"A_L = \frac{D \cdot d}{2}", font_size=32),
            MathTex(r"A_L = \frac{166 \cdot 106}{2}", font_size=32),
            MathTex(r"A_L = 8798cm^2", font_size=32)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(t2, DOWN)

        self.play(Write(t2))
        for linha in area_los:
            self.play(Write(linha))
            self.wait(0.5)

        self.wait(2)
        self.play(FadeOut(t2), FadeOut(area_los))

        # Área do círculo
        t3 = Text("Área do círculo azul", font_size=30).to_edge(RIGHT).shift(UP * 2)

        area_circ = VGroup(
            MathTex(r"A_C = \pi r^2", font_size=32),
            MathTex(r"\pi = \frac{22}{7}", font_size=32),
            MathTex(r"A_C = \frac{22}{7} \cdot 35^2", font_size=32),
            MathTex(r"A_C = 3850cm^2", font_size=32)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(t3, DOWN)

        self.play(Write(t3))
        for linha in area_circ:
            self.play(Write(linha))
            self.wait(0.5)

        self.wait(2)
        self.play(FadeOut(t3), FadeOut(area_circ))

        # Letra A
        t4 = Text("a) Área pintada de verde", font_size=30).to_edge(RIGHT).shift(UP * 2)

        verde = VGroup(
            MathTex(r"A_V = A_R - A_L", font_size=32),
            MathTex(r"A_V = 28000 - 8798", font_size=32),
            MathTex(r"A_V = 19202cm^2", font_size=32),
            MathTex(r"A_V = 1{,}9202m^2", font_size=32),
            MathTex(r"A_V \approx 1{,}92m^2", font_size=34)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(t4, DOWN)

        self.play(Write(t4))
        for linha in verde:
            self.play(Write(linha))
            self.wait(0.5)

        self.wait(2)
        self.play(FadeOut(t4), FadeOut(verde))

        # Letra B
        t5 = Text("b) Porcentagem da região amarela", font_size=30).to_edge(RIGHT).shift(UP * 2)

        amarelo = VGroup(
            MathTex(r"A_A = A_L - A_C", font_size=32),
            MathTex(r"A_A = 8798 - 3850", font_size=32),
            MathTex(r"A_A = 4948cm^2", font_size=32),
            MathTex(r"\% = \frac{4948}{28000} \cdot 100", font_size=32),
            MathTex(r"\% \approx 17{,}67\%", font_size=34)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(t5, DOWN)

        self.play(Write(t5))
        for linha in amarelo:
            self.play(Write(linha))
            self.wait(0.5)

        self.wait(2)
        self.play(FadeOut(t5), FadeOut(amarelo))

        # Resposta final
        final = VGroup(
            Text("Respostas finais", font_size=36),
            MathTex(r"a)\ 1{,}92m^2", font_size=36),
            MathTex(r"b)\ 17{,}67\%", font_size=36)
        ).arrange(DOWN, buff=0.5)

        self.play(FadeOut(bandeira), FadeOut(titulo))
        self.play(Write(final))
        self.wait(4)