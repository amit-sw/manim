from manim import *


class LLMSequenceUpdated(Scene):
    def make_prob_group(self, probs, font_size=24):
        lines = [Text(p, font_size=font_size) for p in probs]
        group = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        return group

    def construct(self):
        title = Text("ChatGPT generates token-by-token", font_size=36, weight=BOLD)
        title.to_edge(UP)
        self.add(title)
        slow = 2.0

        def play_s(*anims, rt=1.0):
            self.play(*anims, run_time=rt * slow)

        def wait_s(t):
            self.wait(t * slow)

        # Left: computer screen
        screen = RoundedRectangle(corner_radius=0.2, width=6.2, height=3.3)
        screen.set_stroke(WHITE, 2)
        screen.to_edge(LEFT, buff=0.6).shift(UP * 0.2)
        screen_label = Text("Computer", font_size=20)
        screen_label.next_to(screen, DOWN, buff=0.15)

        line1 = Text("What is the capital of France?", font_size=24)
        line1.align_to(screen, LEFT).shift(RIGHT * 0.6 + UP * 0.5)
        # Use an invisible placeholder with geometry to avoid zero-size mobject errors
        response_text = ""
        line2 = Text("A", font_size=24).set_opacity(0)
        line2.align_to(screen, LEFT).shift(RIGHT * 0.6 + UP * 0.0)

        play_s(Create(screen), FadeIn(screen_label), FadeIn(line1), FadeIn(line2))

        # Middle: LLM machine
        #llm_box = RoundedRectangle(corner_radius=0.2, width=4.0, height=3.6)
        #llm_box.set_stroke(WHITE, 2)
        #llm_box.move_to(ORIGIN).shift(UP * 0.1)
        #llm_label = Text("LLM", font_size=28, weight=BOLD)
        #llm_label.next_to(llm_box, UP, buff=0.2)
        #play_s(Create(llm_box), FadeIn(llm_label))

        # Strategies text (shown only at step 1)
        strategies_text = VGroup(
            Text("Greedy: Pick the one with the highest odds", font_size=20),
            Text("Top-k: Pick from the k highest-probability tokens; ignore the rest", font_size=18),
            Text("Top-p: Pick from highest-probability tokens with cumulative probability over p", font_size=18),
            Text("Temperature: Adjusts the probability function distribution to increase/reduce peaks", font_size=18),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        strategies_bg = RoundedRectangle(
            corner_radius=0.15,
            width=strategies_text.width + 0.8,
            height=strategies_text.height + 0.6,
            fill_color=GRAY,
            fill_opacity=0.9,
            stroke_width=0,
        )
        strategies = VGroup(strategies_bg, strategies_text)
        strategies.move_to(ORIGIN).shift(UP * 0.2)

        steps = [
            {
                "probs": [
                    'The = 0.6',
                    'A = 0.01',
                    'France = 0.1',
                ],
                "pick": "The",
            },
            {
                "probs": [
                    'capital = 0.9',
                    'city = 0.04',
                    'world = 0.0000001',
                ],
                "pick": "capital",
            },
            {
                "probs": [
                    'of = 0.99',
                    'city = 0.004',
                    'Rome = 0.0000001',
                ],
                "pick": "of",
            },
            {
                "probs": [
                    'France = 0.99',
                    'England = 0.001',
                    'computers = 0.0000001',
                ],
                "pick": "France",
            },
            {
                "probs": [
                    'is = 0.99',
                    'was = 0.004',
                    'can = 0.0000001',
                ],
                "pick": "is",
            },
            {
                "probs": [
                    'Paris = 0.99',
                    'not = 0.004',
                    'world = 0.0000001',
                ],
                "pick": "Paris",
            },
            {
                "probs": [
                    '<EOS> = 0.99',
                    ', = 0.004',
                    'world = 0.0000001',
                ],
                "pick": "<END-OF-STREAM>",
            },
        ]

        current_probs = None
        current_line2 = line2

        for idx, step in enumerate(steps):
            # Build a 2-column table (word | value) and show it to the right of the LLM box
            rows = []
            for p in step["probs"]:
                left, right = p.split(" = ", 1)
                word = left.replace("Prob(next token = ", "").rstrip(")").strip().strip('"')
                rows.append((word, right.strip()))

            max_val = max(float(v) for _, v in rows) if rows else 1.0
            bar_max_width = 2.6
            row_height = 0.55
            word_texts = [Text(w, font_size=26) for w, _ in rows]
            col1_width = max((t.width for t in word_texts), default=1.0) + 0.5
            col2_width = bar_max_width + 0.6
            table_rows = VGroup()
            for (w, v), word_text in zip(rows, word_texts):
                cell1 = Rectangle(width=col1_width, height=row_height, stroke_width=2)
                cell2 = Rectangle(width=col2_width, height=row_height, stroke_width=2)
                bar = Rectangle(
                    width=max(0.08, bar_max_width * (float(v) / max_val)),
                    height=row_height * 0.5,
                    fill_color=BLUE,
                    fill_opacity=1.0,
                    stroke_width=0,
                )
                row_group = VGroup(cell1, cell2)
                row_group.arrange(RIGHT, buff=0)
                word_text.move_to(cell1.get_center())
                word_text.align_to(cell1, LEFT).shift(RIGHT * 0.2)
                bar.move_to(cell2.get_center())
                bar.align_to(cell2, LEFT).shift(RIGHT * 0.2)
                row = VGroup(cell1, cell2, word_text, bar)
                row.word_text = word_text
                row.bar_rect = bar
                table_rows.add(row)
            table_rows.arrange(DOWN, aligned_edge=LEFT, buff=0)
            probs_group = table_rows
            probs_group.next_to(screen, RIGHT, buff=0.8).shift(UP * 0.3)

            if current_probs is None:
                play_s(FadeIn(probs_group))
            else:
                play_s(FadeOut(current_probs), FadeIn(probs_group))
            current_probs = probs_group

            if idx == 0:
                play_s(FadeIn(strategies))
                greedy = strategies_text[0]
                play_s(greedy.animate.set_color(YELLOW))
                wait_s(0.4)
                play_s(greedy.animate.set_color(WHITE))
                play_s(FadeOut(strategies))

            picked = step["pick"]
            winner_row = None
            # Highlight the winner in the table
            if picked != "<END-OF-STREAM>":
                for row in current_probs:
                    if hasattr(row, "word_text") and row.word_text.text == picked:
                        winner_row = row
                        break
                if winner_row is not None:
                    play_s(
                        winner_row.word_text.animate.set_color(YELLOW),
                        winner_row.bar_rect.animate.set_fill(YELLOW),
                    )
                    wait_s(0.6)
                    play_s(
                        winner_row.word_text.animate.set_color(WHITE),
                        winner_row.bar_rect.animate.set_fill(BLUE),
                    )

            if picked != "<END-OF-STREAM>":
                # animate token moving from table to the left response line and update line2
                token = Text(picked, font_size=24)
                if winner_row is not None:
                    token.move_to(winner_row.word_text.get_center())
                else:
                    token.move_to(current_probs.get_center())
                self.add(token)
                target_x = min(
                    current_line2.get_right()[0] + 0.3,
                    screen.get_right()[0] - 0.4,
                )
                target_pos = np.array([target_x, current_line2.get_center()[1], 0.0])
                play_s(token.animate.move_to(target_pos))
                response_text = (response_text + (" " if response_text else "") + picked).strip()
                new_line2 = Text(response_text, font_size=24)
                new_line2.align_to(screen, LEFT).shift(RIGHT * 0.6 + UP * 0.0)
                play_s(Transform(current_line2, new_line2), FadeOut(token))
            else:
                # Flash the end-of-stream row
                eos_row = None
                for row in current_probs:
                    if hasattr(row, "word_text") and row.word_text.text == "<END-OF-STREAM>":
                        eos_row = row
                        break
                if eos_row is not None:
                    play_s(
                        eos_row.word_text.animate.set_color(YELLOW),
                        eos_row.bar_rect.animate.set_fill(YELLOW),
                    )
                    wait_s(0.6)
                    play_s(
                        eos_row.word_text.animate.set_color(WHITE),
                        eos_row.bar_rect.animate.set_fill(BLUE),
                    )

            wait_s(0.6)

        wait_s(1.0)
        if current_probs is not None:
            play_s(FadeOut(current_probs))
