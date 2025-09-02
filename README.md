# Imranslab Internship Animation Project

## Project Overview

This is my first project for the internship program at Imranslab. The goal is to create an animated video introducing myself, using the Manim framework. The animation features an intro and outro with the company logo (SVG), and a body section with narration about myself.

---

## Storyboarding and Planning

### Scene-by-Scene Breakdown

| Scene   | Visuals & Animation                        | Narration Line                                                                 |
|---------|--------------------------------------------|-------------------------------------------------------------------------------|
| **Intro**   | Company logo (SVG) draw-in, pulse, pink circle, fade out      | “Welcome to Imranslab.”                                                       |
| **Body 1**  | Centered text, write, fade out             | “My name is Nasemul, and I am a Computer Science and Engineering major.”      |
| **Body 2**  | Centered text, write, fade out             | “I have a strong passion for programming and enjoy spending time playing video games.” |
| **Body 3**  | Centered text, write, fade out             | “I also love building web applications and exploring new technologies.”        |
| **Body 4**  | Centered text, write, fade out             | “I am truly excited about this internship at Imranslab and grateful for this opportunity.” |
| **Outro**   | Company logo (SVG) fade-in, pink circle, fade out             | “Thank you for watching.”                                                     |

### Storyboard Steps Aligned with Narration

1. **Intro Scene**
    - Display the company logo (SVG) in the center.
    - Animate the logo with a draw-in effect and a gentle pulse.
    - Create a pink circle around the logo.
    - Fade out both logo and circle.
    - *Narration*: “Welcome to Imranslab.”

2. **Body Scene**
    - For each narration line:
        - Show the text, centered and wrapped.
        - Animate the text being written.
        - Pause for readability.
        - Fade out the text before the next appears.
    - *Narration*:
        1. “My name is Nasemul, and I am a Computer Science and Engineering major.”
        2. “I have a strong passion for programming and enjoy spending time playing video games.”
        3. “I also love building web applications and exploring new technologies.”
        4. “I am truly excited about this internship at Imranslab and grateful for this opportunity.”

3. **Outro Scene**
    - Display the company logo (SVG) again, centered, with a fade-in.
    - Create a pink circle around the logo.
    - Fade out both logo and circle.
    - *Narration*: “Thank you for watching.”

---

## Technical Details

### Framework

- **Manim**: Python-based mathematical animation engine.
- **SVG Logo**: Used for company branding in intro and outro.

### File Structure

```
hello.py           # Main animation script
file.svg           # Company logo (SVG format)
media/             # (Optional) Output and resource folders
```

### Key Features

- **SVG Logo Animation**: Draws and animates the company logo, removes white background for transparency.
- **Text Animation**: Narration lines are displayed one by one, centered and animated.
- **Scene Management**: Clear separation of intro, body, and outro for maintainability.

### How to Run

1. Install Manim:
    ```bash
    pip install manim
    ```
2. Render the animation:
    ```bash
    manim -pql nasemul_intro_video.py nasemulIntro
    ```
    - `-pql` for quick, low-quality preview. Use `-pqh` for high quality.

### Removing White Background from SVG

- The script includes a helper function to detect and remove a large white background from the SVG logo, ensuring transparency in the animation.

---

## Code Walkthrough

- **`intro()`**: Loads and animates the logo, creates a pink circle, and fades out.
- **`body()`**: Iterates through narration lines, animates each as centered text, and fades out before the next.
- **`outro()`**: Repeats logo and circle animation for the closing scene.

---

## Customization Tips

- Adjust logo size with `logo.set(height=...)` for best fit.
- Change circle color by modifying the `color` argument.
- Edit narration lines in the `lines` list in the `body()` method.

---

## Credits

- **Author**: Nasemul
- **Company**: Imranslab Internship Program
- **Framework**: [Manim](https://www.manim.community/)

---

## License

This project is for educational and demonstration purposes as part of the Imranslab internship program.
# imranslab-assignment-1
