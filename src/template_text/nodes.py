class TemplateText:
    @classmethod
    def INPUT_TYPES(cls):
        festivals = [
            "農曆新年 (Lunar New Year)",
            "元宵節 (Lantern Festival)",
            "端午節 (Dragon Boat Festival)",
            "中秋節 (Mid-Autumn Festival)",
            "七夕情人節 (Qixi Festival)",
            "重陽節 (Double Ninth Festival)",
            "冬至 (Winter Solstice)",
            "聖誕節 (Christmas)",
            "萬聖節 (Halloween)",
            "新年元旦 (New Year)",
            "情人節 (Valentine's Day)",
            "母親節 (Mother's Day)",
            "父親節 (Father's Day)",
            "復活節 (Easter)",
            "感恩節 (Thanksgiving)",
            "清明節 (Qingming Festival)",
            "生日快樂 (Birthday)",
            "新婚快樂 (Wedding)",
            "畢業快樂 (Graduation)",
            "早日康復 (Get Well Soon)",
            "謝謝你 (Thank You)",
            "祝你好運 (Good Luck)",
            "教師節 (Teacher's Day)",
            "兒童節 (Children's Day)",
            "喬遷之喜 (Housewarming)",
            "新工作順利 (New Job)"
        ]

        styles = [
            "可愛貼圖風 (Sticker)",
            "3D渲染風 (3D Render)",
            "日系動漫風 (Anime)",
            "水彩畫風 (Watercolor)",
            "像素藝術風 (Pixel Art)",
            "油畫風 (Oil Painting)",
            "簡約線條風 (Line Art)",
            "水墨畫風 (Ink Wash)",
            "復古海報風 (Vintage Poster)",
            "Q版人物風 (Chibi)"
        ]

        return {
            "required": {
                "template": ("STRING", {
                    "multiline": True,
                    "default": "Create a festive sticker of a person who strongly resembles the person in the provided image.\nThe sticker should be in {style}.\nThe theme is {festival}.\nwith festive decorations in the background.",
                    "placeholder": "Enter template with {style} and {festival} variables"
                }),
                "festival": (festivals,),
                "style": (styles,),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "generate_prompt"
    CATEGORY = "text processing"
    DESCRIPTION = "Generate prompt text using template with style and festival selections"

    def generate_prompt(self, template, festival, style):
        # Map festival display names to their prompt texts
        festival_prompts = {
            "農曆新年 (Lunar New Year)": "Lunar New Year celebration",
            "元宵節 (Lantern Festival)": "Lantern Festival with beautiful lanterns",
            "端午節 (Dragon Boat Festival)": "Dragon Boat Festival with zongzi and dragon boats",
            "中秋節 (Mid-Autumn Festival)": "Mid-Autumn Festival with mooncakes and full moon",
            "七夕情人節 (Qixi Festival)": "Qixi Festival, Chinese Valentine's Day",
            "重陽節 (Double Ninth Festival)": "Double Ninth Festival, climbing mountains",
            "冬至 (Winter Solstice)": "Winter Solstice family gathering",
            "聖誕節 (Christmas)": "Christmas with Christmas tree and gifts",
            "萬聖節 (Halloween)": "Halloween with pumpkins and costumes",
            "新年元旦 (New Year)": "New Year's Day celebration with fireworks",
            "情人節 (Valentine's Day)": "Valentine's Day with hearts and roses",
            "母親節 (Mother's Day)": "Mother's Day with carnations and love",
            "父親節 (Father's Day)": "Father's Day celebration",
            "復活節 (Easter)": "Easter with colorful eggs and bunnies",
            "感恩節 (Thanksgiving)": "Thanksgiving with turkey and family dinner",
            "清明節 (Qingming Festival)": "Qingming Festival, remembering ancestors",
            "生日快樂 (Birthday)": "Happy Birthday celebration with cake and balloons",
            "新婚快樂 (Wedding)": "Wedding celebration",
            "畢業快樂 (Graduation)": "Graduation ceremony",
            "早日康復 (Get Well Soon)": "Get well soon, wishing a speedy recovery",
            "謝謝你 (Thank You)": "A heartfelt thank you",
            "祝你好運 (Good Luck)": "Wishing good luck",
            "教師節 (Teacher's Day)": "Happy Teacher's Day",
            "兒童節 (Children's Day)": "Happy Children's Day",
            "喬遷之喜 (Housewarming)": "Housewarming party",
            "新工作順利 (New Job)": "Celebrating a new job"
        }

        # Map style display names to their prompt texts
        style_prompts = {
            "可愛貼圖風 (Sticker)": "a cute, glossy sticker style with a thick white border",
            "3D渲染風 (3D Render)": "a 3D rendered character style, Pixar-like",
            "日系動漫風 (Anime)": "a vibrant anime manga style",
            "水彩畫風 (Watercolor)": "a soft and beautiful watercolor painting style",
            "像素藝術風 (Pixel Art)": "a retro 16-bit pixel art style",
            "油畫風 (Oil Painting)": "a classic oil painting style with visible brushstrokes",
            "簡約線條風 (Line Art)": "a clean and simple black and white line art style",
            "水墨畫風 (Ink Wash)": "a traditional Chinese ink wash painting style",
            "復古海報風 (Vintage Poster)": "a vintage poster style from the 1950s",
            "Q版人物風 (Chibi)": "a super deformed chibi character style, very cute with a large head"
        }

        # Get the actual prompt texts for substitution
        festival_text = festival_prompts.get(festival, "")
        style_text = style_prompts.get(style, "")

        # Perform substitution
        try:
            result = template.replace("{festival}", festival_text).replace("{style}", style_text)
        except Exception:
            result = template

        return (result,)
