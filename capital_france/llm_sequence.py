from manim import *


class LLMSequence(Scene):
    def make_text_block(self, lines, font_size=30, font="DejaVu Sans", color=WHITE, buff=0.2):
        texts = VGroup(*[Text(line, font=font, font_size=font_size, color=color) for line in lines])
        texts.arrange(DOWN, aligned_edge=LEFT, buff=buff)
        return texts

    def make_slide(self, title, blocks):
        title_mob = Text(title, font_size=44, weight=BOLD)
        if blocks:
            body = VGroup(*blocks).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
            slide = VGroup(title_mob, body).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        else:
            slide = VGroup(title_mob)
        slide.to_edge(UP, buff=0.6).to_edge(LEFT, buff=0.8)
        return slide

    def transition_to(self, current, nxt):
        if current is None:
            self.play(FadeIn(nxt, shift=DOWN * 0.2))
        else:
            self.play(FadeOut(current, shift=DOWN * 0.2), FadeIn(nxt, shift=DOWN * 0.2))

    def construct(self):
        code_font = "DejaVu Sans Mono"

        slides = []

        # Slide 5
        slides.append(self.make_slide("What happens when you \"send\" to ChatGPT?", []))

        # Slide 6
        bullets = self.make_text_block(
            [
                "- Your computer sends this message to OpenAI servers",
                "- The server sends a request to the \"LLM Harness\" that looks like...",
            ],
            font_size=28,
        )
        code_block = self.make_text_block(
            [
                "<SYSTEM>",
                "You are ChatGPT, a large language model based on the GPT-5 model and trained by OpenAI. Knowledge cutoff:",
                "2024-06 Current date: ....",
                "</SYSTEM>",
                "<USER>",
                "What is the capital of France?",
                "</USER>",
                "<ASSISTANT>",
            ],
            font_size=22,
            font=code_font,
        )
        slides.append(self.make_slide("Initial steps (highly simplified)", [bullets, code_block]))

        # Slide 7
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"The\") = 0.6",
                            "Prob(next token = \"A\") = 0.01",
                            "Prob(next token = \"France\") = 0.1",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 8
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(["1)", "2)", "3)", "4)"], font_size=26, buff=0.1),
                    self.make_text_block(
                        [
                            "Prob(next token = \"The\") = 0.6",
                            "Prob(next token = \"A\") = 0.01",
                            "Prob(next token = \"France\") = 0.1",
                            "...",
                            "Many strategies available:",
                            "Greedy: Pick the one with the highest odds",
                            "Top-k: Pick from the k highest-probability tokens; ignore the rest",
                            "Top-p: Pick from highest-probability tokens with cumulative probability over p",
                            "Temperature: Adjusts the probability function distribution to increase/reduce peaks",
                        ],
                        font_size=24,
                    ),
                ],
            )
        )

        # Slide 9
        slides.append(
            self.make_slide(
                "The LLM harness adds one token, and then re-starts the process",
                [
                    self.make_text_block(
                        [
                            "<SYSTEM>",
                            "You are ChatGPT, a large language model based on the GPT-5 model and trained by",
                            "OpenAI. Knowledge cutoff: 2024-06 Current date: ....",
                            "</SYSTEM>",
                            "<USER>",
                            "What is the capital of France?",
                            "</USER>",
                            "<ASSISTANT>",
                            "The",
                        ],
                        font_size=22,
                        font=code_font,
                    )
                ],
            )
        )

        # Slide 10
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"capital\") = 0.9",
                            "Prob(next token = \"city\") = 0.04",
                            "Prob(next token = \"world\") = 0.0000001",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 11
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(["1)", "2)", "3)", "4)"], font_size=26, buff=0.1),
                    self.make_text_block(
                        [
                            "Prob(next token = \"capital\") = 0.9",
                            "Prob(next token = \"city\") = 0.04",
                            "Prob(next token = \"world\") = 0.0000001",
                            "...",
                            "Many strategies available:",
                            "Greedy: Pick the one with the highest odds",
                            "Top-k: Pick from the k highest-probability tokens; ignore the rest",
                            "Top-p: Pick from highest-probability tokens with cumulative probability over p",
                            "Temperature: Adjusts the probability function distribution to increase/reduce peaks",
                        ],
                        font_size=24,
                    ),
                ],
            )
        )

        # Slide 12
        slides.append(
            self.make_slide(
                "The LLM harness adds one token, and then re-starts the process",
                [
                    self.make_text_block(
                        [
                            "<SYSTEM>",
                            "You are ChatGPT, a large language model based on the GPT-5 model and trained by",
                            "OpenAI. Knowledge cutoff: 2024-06 Current date: ....",
                            "</SYSTEM>",
                            "<USER>",
                            "What is the capital of France?",
                            "</USER>",
                            "<ASSISTANT>",
                            "The capital",
                        ],
                        font_size=22,
                        font=code_font,
                    )
                ],
            )
        )

        # Slide 13
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"of\") = 0.99",
                            "Prob(next token = \"city\") = 0.004",
                            "Prob(next token = \"Rome\") = 0.0000001",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 14
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(["1)", "2)", "3)", "4)"], font_size=26, buff=0.1),
                    self.make_text_block(
                        [
                            "Prob(next token = \"of\") = 0.99",
                            "Prob(next token = \"city\") = 0.004",
                            "Prob(next token = \"Rome\") = 0.0000001",
                            "...",
                            "Many strategies available:",
                            "Greedy: Pick the one with the highest odds",
                            "Top-k: Pick from the k highest-probability tokens; ignore the rest",
                            "Top-p: Pick from highest-probability tokens with cumulative probability over p",
                            "Temperature: Adjusts the probability function distribution to increase/reduce peaks",
                        ],
                        font_size=24,
                    ),
                ],
            )
        )

        # Slide 15
        slides.append(
            self.make_slide(
                "The LLM harness adds one token, and then re-starts the process",
                [
                    self.make_text_block(
                        [
                            "<SYSTEM>",
                            "You are ChatGPT, a large language model based on the GPT-5 model and trained by",
                            "OpenAI. Knowledge cutoff: 2024-06 Current date: ....",
                            "</SYSTEM>",
                            "<USER>",
                            "What is the capital of France?",
                            "</USER>",
                            "<ASSISTANT>",
                            "The capital of",
                        ],
                        font_size=22,
                        font=code_font,
                    )
                ],
            )
        )

        # Slide 16
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"France\") = 0.99",
                            "Prob(next token = \"England\") = 0.001",
                            "Prob(next token = \"computers\") = 0.0000001",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 17
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(["1)", "2)", "3)", "4)"], font_size=26, buff=0.1),
                    self.make_text_block(
                        [
                            "Prob(next token = \"France\") = 0.99",
                            "Prob(next token = \"England\") = 0.001",
                            "Prob(next token = \"computers\") = 0.0000001",
                            "...",
                            "Many strategies available:",
                            "Greedy: Pick the one with the highest odds",
                            "Top-k: Pick from the k highest-probability tokens; ignore the rest",
                            "Top-p: Pick from highest-probability tokens with cumulative probability over p",
                            "Temperature: Adjusts the probability function distribution to increase/reduce peaks",
                        ],
                        font_size=24,
                    ),
                ],
            )
        )

        # Slide 18
        slides.append(
            self.make_slide(
                "The LLM harness adds one token, and then re-starts the process",
                [
                    self.make_text_block(
                        [
                            "<SYSTEM>",
                            "You are ChatGPT, a large language model based on the GPT-5 model and trained by",
                            "OpenAI. Knowledge cutoff: 2024-06 Current date: ....",
                            "</SYSTEM>",
                            "<USER>",
                            "What is the capital of France?",
                            "</USER>",
                            "<ASSISTANT>",
                            "The capital of France",
                        ],
                        font_size=22,
                        font=code_font,
                    )
                ],
            )
        )

        # Slide 19
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"is\") = 0.99",
                            "Prob(next token = \"was\") = 0.004",
                            "Prob(next token = \"can\") = 0.0000001",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 20
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(["1)", "2)", "3)", "4)"], font_size=26, buff=0.1),
                    self.make_text_block(
                        [
                            "Prob(next token = \"is\") = 0.99",
                            "Prob(next token = \"was\") = 0.004",
                            "Prob(next token = \"can\") = 0.0000001",
                            "...",
                            "Many strategies available:",
                            "Greedy: Pick the one with the highest odds",
                            "Top-k: Pick from the k highest-probability tokens; ignore the rest",
                            "Top-p: Pick from highest-probability tokens with cumulative probability over p",
                            "Temperature: Adjusts the probability function distribution to increase/reduce peaks",
                        ],
                        font_size=24,
                    ),
                ],
            )
        )

        # Slide 21
        slides.append(
            self.make_slide(
                "The LLM harness adds one token, and then re-starts the process",
                [
                    self.make_text_block(
                        [
                            "<SYSTEM>",
                            "You are ChatGPT, a large language model based on the GPT-5 model and trained by",
                            "OpenAI. Knowledge cutoff: 2024-06 Current date: ....",
                            "</SYSTEM>",
                            "<USER>",
                            "What is the capital of France?",
                            "</USER>",
                            "<ASSISTANT>",
                            "The capital of France is",
                        ],
                        font_size=22,
                        font=code_font,
                    )
                ],
            )
        )

        # Slide 22
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"Paris\") = 0.99",
                            "Prob(next token = \"not\") = 0.004",
                            "Prob(next token = \"world\") = 0.0000001",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 23
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(["1)", "2)", "3)", "4)"], font_size=26, buff=0.1),
                    self.make_text_block(
                        [
                            "Prob(next token = \"Paris\") = 0.99",
                            "Prob(next token = \"not\") = 0.004",
                            "Prob(next token = \"world\") = 0.0000001",
                            "...",
                            "Many strategies available:",
                            "Greedy: Pick the one with the highest odds",
                            "Top-k: Pick from the k highest-probability tokens; ignore the rest",
                            "Top-p: Pick from highest-probability tokens with cumulative probability over p",
                            "Temperature: Adjusts the probability function distribution to increase/reduce peaks",
                        ],
                        font_size=24,
                    ),
                ],
            )
        )

        # Slide 24
        slides.append(
            self.make_slide(
                "The LLM harness adds one token, and then re-starts the process",
                [
                    self.make_text_block(
                        [
                            "<SYSTEM>",
                            "You are ChatGPT, a large language model based on the GPT-5 model and trained by",
                            "OpenAI. Knowledge cutoff: 2024-06 Current date: ....",
                            "</SYSTEM>",
                            "<USER>",
                            "What is the capital of France?",
                            "</USER>",
                            "<ASSISTANT>",
                            "The capital of France is Paris",
                        ],
                        font_size=22,
                        font=code_font,
                    )
                ],
            )
        )

        # Slide 25
        slides.append(
            self.make_slide(
                "The core LLM machinery generates probability of every token",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"<END-OF-STREAM>\") = 0.99",
                            "Prob(next token = \",\") = 0.004",
                            "Prob(next token = \"world\") = 0.0000001",
                            "...",
                            "For each of the ~200K tokens in the model's vocabulary.",
                        ],
                        font_size=28,
                    )
                ],
            )
        )

        # Slide 26
        slides.append(
            self.make_slide(
                "The LLM harness \"samples\" from this distribution",
                [
                    self.make_text_block(
                        [
                            "Prob(next token = \"<END-OF-STREAM>\") = 0.99",
                            "Prob(next token = \",\") = 0.004",
                            "Prob(next token = \"world\") = 0.0000001",
                            "...",
                            "If it select the special token \"<END-OF-STREAM>\", then that terminates this process.",
                        ],
                        font_size=24,
                    )
                ],
            )
        )

        # Slide 27
        final_block = self.make_text_block(
            ["The capital of France is Paris"],
            font_size=32,
            font=code_font,
        )
        slides.append(self.make_slide("And you see", [final_block]))

        current = None
        for slide in slides:
            self.transition_to(current, slide)
            self.wait(1.0)
            current = slide

        self.wait(1.0)
