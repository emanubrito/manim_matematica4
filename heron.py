from manim import *

class Heron(Scene):
    def construct(self):
        # Titulo
        titulo = Text("Dedução da Fórmula de Heron", font_size=36)
        titulo.to_edge(UP)

        self.play(Write(titulo))
        self.wait(1)

        # triangulo
        A = np.array([0, 2.4, 0])
        B = np.array([-3.5, -1.5, 0])
        C = np.array([3.5, -1.5, 0])
        H = np.array([0, -1.5, 0])

        triangulo = Polygon(A, B, C, color=WHITE)
        altura = DashedLine(A, H, color=YELLOW)

        label_A = MathTex("A").next_to(A, UP)
        label_B = MathTex("B").next_to(B, LEFT)
        label_C = MathTex("C").next_to(C, RIGHT)
        label_H = MathTex("H").next_to(H, DOWN)

        lado_a = MathTex("a").next_to(Line(B, C), DOWN)
        lado_b = MathTex("b").next_to(Line(A, C), RIGHT)
        lado_c = MathTex("c").next_to(Line(A, B), LEFT)

        h_label = MathTex("h").next_to(altura, RIGHT)

        self.play(Create(triangulo))
        self.play(
            Write(label_A),
            Write(label_B),
            Write(label_C)
        )
        self.play(Write(lado_a), Write(lado_b), Write(lado_c))
        self.wait(1)

        self.play(Create(altura), Write(label_H), Write(h_label))
        self.wait(1)

        # divisao da base
        x_label = MathTex("x").next_to(Line(B, H), DOWN)
        ax_label = MathTex("a-x").next_to(Line(H, C), DOWN)

        self.play(Transform(lado_a, VGroup(x_label, ax_label)))
        self.wait(1)

        # mover triangulo para a esquerda
        grupo_figura = VGroup(
            triangulo, altura, label_A, label_B, label_C,
            label_H, lado_b, lado_c, h_label, lado_a
        )

        self.play(grupo_figura.animate.scale(0.8).to_edge(LEFT))
        self.wait(1)

        # equacoes de pitagoras
        eq1 = MathTex(r"c^2 = h^2 + x^2")
        eq2 = MathTex(r"b^2 = h^2 + (a-x)^2")
        eqs = VGroup(eq1, eq2).arrange(DOWN, aligned_edge=LEFT)
        eqs.to_edge(RIGHT).shift(UP)

        self.play(Write(eq1))
        self.play(Write(eq2))
        self.wait(1)

        # isolando h²
        eq3 = MathTex(r"h^2 = c^2 - x^2")
        eq3.next_to(eqs, DOWN, buff=0.7)

        self.play(Write(eq3))
        self.wait(1)

        # substituiçao
        eq4 = MathTex(
            r"b^2 = c^2 - x^2 + (a-x)^2"
        )
        eq4.next_to(eq3, DOWN, buff=0.7)

        self.play(Write(eq4))
        self.wait(1)

        eq5 = MathTex(
            r"b^2 = c^2 - x^2 + a^2 -2ax + x^2"
        )
        eq5.move_to(eq4)

        self.play(Transform(eq4, eq5))
        self.wait(1)

        eq6 = MathTex(
            r"x = \frac{a^2 - b^2 + c^2}{2a}"
        )
        eq6.next_to(eq4, DOWN, buff=0.7)

        self.play(Write(eq6))
        self.wait(2)

        # limpa tela
        self.play(
            FadeOut(eqs),
            FadeOut(eq3),
            FadeOut(eq4),
            FadeOut(eq6),
            FadeOut(grupo_figura)
        )

        # parte h²
        titulo2 = Text("Substituindo em h²", font_size=34).to_edge(UP)
        self.play(Transform(titulo, titulo2))

        h2_1 = MathTex(
            r"h^2 = c^2 - \left(\frac{a^2-b^2+c^2}{2a}\right)^2"
        )

        h2_2 = MathTex(
            r"h^2 = \frac{4a^2c^2-(a^2-b^2+c^2)^2}{4a^2}"
        )

        grupo_h = VGroup(h2_1, h2_2).arrange(DOWN, buff=0.8)
        grupo_h.move_to(ORIGIN)

        self.play(Write(h2_1))
        self.wait(1)
        self.play(Write(h2_2))
        self.wait(2)

        # área
        self.play(FadeOut(grupo_h))

        titulo3 = Text("Usando a área do triângulo", font_size=34).to_edge(UP)
        self.play(Transform(titulo, titulo3))

        area1 = MathTex(r"A = \frac{a \cdot h}{2}")
        area2 = MathTex(r"A^2 = \frac{a^2 \cdot h^2}{4}")

        grupo_area = VGroup(area1, area2).arrange(DOWN, buff=0.8)
        grupo_area.move_to(ORIGIN)

        self.play(Write(area1))
        self.play(Write(area2))
        self.wait(2)

        self.play(FadeOut(grupo_area))

        # fatoraçao
        titulo4 = Text("Fatorando a expressão", font_size=34).to_edge(UP)
        self.play(Transform(titulo, titulo4))

        fat1 = MathTex(
            r"A^2 = \frac{(2ac)^2-(a^2-b^2+c^2)^2}{16}"
        )

        fat2 = MathTex(
            r"A^2 = \frac{[2ac+(a^2-b^2+c^2)]"
            r"[2ac-(a^2-b^2+c^2)]}{16}"
        )

        fat3 = MathTex(
            r"A^2 = \frac{[(a+c)^2-b^2]"
            r"[b^2-(a-c)^2]}{16}"
        )

        grupo_fat = VGroup(fat1, fat2, fat3).arrange(DOWN, buff=0.7)
        grupo_fat.scale(0.85)
        grupo_fat.move_to(ORIGIN)

        self.play(Write(fat1))
        self.wait(1)
        self.play(Write(fat2))
        self.wait(1)
        self.play(Write(fat3))
        self.wait(2)

        self.play(FadeOut(grupo_fat))

        # semiperimetro
        titulo5 = Text("Introduzindo o semiperímetro", font_size=34).to_edge(UP)
        self.play(Transform(titulo, titulo5))

        p1 = MathTex(r"p = \frac{a+b+c}{2}")
        p2 = MathTex(r"p-a = \frac{-a+b+c}{2}")
        p3 = MathTex(r"p-b = \frac{a-b+c}{2}")
        p4 = MathTex(r"p-c = \frac{a+b-c}{2}")

        grupo_p = VGroup(p1, p2, p3, p4).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        grupo_p.move_to(ORIGIN)

        self.play(Write(p1))
        self.play(Write(p2))
        self.play(Write(p3))
        self.play(Write(p4))
        self.wait(2)

        self.play(FadeOut(grupo_p))

        # formula final
        titulo6 = Text("Fórmula de Heron", font_size=40).to_edge(UP)
        self.play(Transform(titulo, titulo6))

        final1 = MathTex(
            r"A^2 = p(p-a)(p-b)(p-c)"
        )

        final2 = MathTex(
            r"A = \sqrt{p(p-a)(p-b)(p-c)}"
        )

        final_group = VGroup(final1, final2).arrange(DOWN, buff=1)
        final_group.move_to(ORIGIN)

        self.play(Write(final1))
        self.wait(1)
        self.play(Write(final2))
        self.wait(3)

        self.play(final2.animate.scale(1.2).set_color(YELLOW))
        self.wait(3)