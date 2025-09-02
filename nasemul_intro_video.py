from manim import (
    Scene, Text, Write, Create, Circle, FadeIn, FadeOut, Square, Rotate, PI, ORIGIN, PINK, WHITE, linear, Paragraph, SVGMobject, DrawBorderThenFill
)
from manim.utils.color import color_to_rgb  # add this import
from gtts import gTTS  # NEW
from pathlib import Path  # NEW
import hashlib  # NEW

class nasemulIntro(Scene):
    def construct(self):
        self.intro()
        self.body()
        self.outro()

    # for removing white background from SVG logo
    def _remove_white_bg(self, logo, white_thresh=0.95, area_frac=0.5):
        """
        Make a large, opaque white background shape transparent.
        - white_thresh: how close to white (0..1) each RGB channel must be.
        - area_frac: shape must cover at least this fraction of the logo's bbox area.
        """
        total_area = logo.width * logo.height
        for m in logo.family_members_with_points():
            # Only consider filled shapes
            if m.get_fill_opacity() >= 0.99:
                r, g, b = color_to_rgb(m.get_fill_color())
                is_whiteish = (r >= white_thresh and g >= white_thresh and b >= white_thresh)
                is_large = (m.width * m.height) >= (area_frac * total_area)
                if is_whiteish and is_large:
                    m.set_fill(opacity=0)
                    m.set_stroke(opacity=0)

    # NEW: Google TTS helper (caches MP3s in ./tts_cache)
    def _tts(self, text: str, lang: str = "en", slow: bool = False) -> str:
        norm = " ".join(text.split())  # collapse whitespace/newlines
        out_dir = Path(__file__).parent / "tts_cache"
        out_dir.mkdir(parents=True, exist_ok=True)
        key = hashlib.md5(f"{lang}|{slow}|{norm}".encode("utf-8")).hexdigest()
        mp3_path = out_dir / f"{key}.mp3"
        if not mp3_path.exists():
            gTTS(text=norm, lang=lang, slow=slow).save(str(mp3_path))
        return str(mp3_path)

    # intro of the animation
    def intro(self):
        logo = SVGMobject("file.svg").set_z_index(10)
        logo.set(height=3.0)
        logo.move_to(ORIGIN)
        self._remove_white_bg(logo)  # remove white background if present

        circle = Circle(color=PINK, stroke_width=6).scale(3)

        self.play(DrawBorderThenFill(logo), run_time=1.5)
        self.play(Create(circle), run_time=2.0)
        self.play(logo.animate.scale(1.08), run_time=0.3)
        self.play(logo.animate.scale(1/1.08), run_time=0.3)
        self.wait(1.0)
        self.play(FadeOut(logo, circle), run_time=1.0)

    # body of the animation
    def body(self):
        lines = [
            "My name is Nasemul,\nand I am a Computer Science and\n Engineering major.",
            "I have a strong passion for programming\nand enjoy spending time playing video games.",
            "I also love building web applications\nand exploring new technologies.",
            "I am truly excited about \nthis internship at Imranslab\nand grateful for this opportunity.",
        ]
        for s in lines:
            audio_fp = self._tts(s.replace("\n", " "))  # NEW: synthesize or reuse cached MP3
            t = Paragraph(*s.split("\n"), alignment="center", font_size=42)
            t.move_to(ORIGIN)
            self.add_sound(audio_fp)  # NEW: start audio with the text animation
            self.play(Write(t), run_time=2.5)
            self.wait(1.0)
            self.play(FadeOut(t), run_time=0.7)
            self.clear()

    # outro of the animation
    def outro(self):
        logo = SVGMobject("file.svg").set_z_index(10)
        logo.set(height=3.0)
        logo.move_to(ORIGIN)
        self._remove_white_bg(logo)  # remove white background if present

        circle = Circle(color=PINK, stroke_width=6).scale(3)

        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(Create(circle), run_time=1.5)
        self.play(FadeOut(logo, circle), run_time=1.0)