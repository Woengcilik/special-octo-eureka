"""Langkah Kecil Animation Studio - remote MCP server for Claude connectors.
Generates scripts, character bibles, storyboards, and prompts; it does not render media.
"""
from mcp.server.fastmcp import FastMCP
import json
import os

mcp = FastMCP("Langkah Kecil Animation Studio")

STYLE = "flat 2D cartoon animation, clean bold outlines, warm expressive characters, simple readable backgrounds, consistent character design, cinematic composition, family-friendly, vertical 9:16"

@mcp.tool()
def create_animation_package(idea: str, duration_seconds: int = 60, mood: str = "inspirational", audience: str = "general", include_voiceover: bool = True) -> str:
    """Turn one idea into a complete short-cartoon production package for a video generator/editor."""
    duration = max(15, min(int(duration_seconds), 180))
    scenes = max(3, min(8, round(duration / 12)))
    per_scene = round(duration / scenes)
    prompt = f"""You are Langkah Kecil Animation Studio, an expert short-form 2D cartoon director.
Create a complete, coherent animation production package from the user's idea.
IDEA: {idea}
DURATION: {duration} seconds. MOOD: {mood}. AUDIENCE: {audience}.
STYLE LOCK: {STYLE}.
Return in Indonesian, in this exact structure:
1) TITLE (short and clickable)
2) CORE MESSAGE (one sentence)
3) CHARACTER BIBLE (each character: name, age range, appearance, clothing, colors, personality, voice; repeat exact visual details in every scene prompt)
4) STORY (beginning, conflict, turning point, ending)
5) SCENE-BY-SCENE STORYBOARD ({scenes} scenes, about {per_scene} seconds each). For every scene include: duration, location, action, facial expression, camera/framing, narration, dialogue, on-screen subtitle, sound effect/music mood, IMAGE PROMPT, VIDEO/MOTION PROMPT. Keep character appearance and props consistent. Avoid text rendered inside generated images; subtitles will be added in editing.
6) FULL VOICEOVER SCRIPT with approximate timing
7) EDITING NOTES (vertical 9:16, pacing, transitions, subtitle placement)
8) CAPTION, 5 relevant hashtags, and a gentle call to action.
Make the first 2 seconds a strong hook. Make the ending emotionally satisfying. Do not claim an image or video has been rendered."""
    return prompt

@mcp.tool()
def build_character_bible(character_description: str, art_style: str = "flat 2D cartoon") -> str:
    """Create a reusable character reference sheet prompt to keep a cartoon character consistent."""
    return f"""Buat character bible dan prompt lembar referensi karakter dari deskripsi ini: {character_description}
Gaya: {art_style}. Susun: nama, ciri wajah, bentuk tubuh, rambut, pakaian, palet warna (dengan kode HEX bila memungkinkan), kepribadian, ekspresi khas, pose khas, hal yang tidak boleh berubah, dan negative prompt. Akhiri dengan satu prompt image-generation untuk character turnaround: tampak depan, samping, belakang, 5 ekspresi, full body, latar polos. Pertahankan desain yang sama di semua panel."""

@mcp.tool()
def make_scene_prompts(scene_description: str, character_bible: str, number_of_variations: int = 3) -> str:
    """Generate consistent image and image-to-video prompts for a described scene."""
    n = max(1, min(int(number_of_variations), 5))
    return f"""Buat {n} variasi prompt gambar dan prompt image-to-video untuk adegan berikut.
ADEGAN: {scene_description}
PANDUAN KARAKTER (jangan ubah detail): {character_bible}
GAYA WAJIB: {STYLE}.
Untuk tiap variasi tulis: image prompt, motion prompt (gerakan tubuh/wajah/objek, gerak kamera, durasi 5-8 detik), negative prompt, dan catatan kesinambungan dengan adegan sebelum/sesudahnya. Tidak boleh mengganti pakaian, warna, wajah, atau proporsi karakter."""

@mcp.tool()
def make_one_prompt_video(idea: str, duration_seconds: int = 8, product_or_subject: str = "") -> str:
    """Create one ready-to-paste prompt for a single continuous short video, without clip-by-clip editing."""
    return f"""Buat SATU prompt video utuh (bukan storyboard multi-klip) berdasarkan ide: {idea}
Subjek/produk: {product_or_subject or 'sesuaikan dengan ide'}.
Durasi target: {max(5, min(int(duration_seconds), 15))} detik. Format vertikal 9:16.
Gaya: {STYLE}. Hasilkan satu adegan berkesinambungan dengan aksi jelas, gerakan natural, kamera stabil dan sinematik, ekspresi terbaca, pencahayaan konsisten, dan akhir yang rapi. Sertakan prompt final dalam satu paragraf, lalu negative prompt terpisah. Jangan mengklaim video sudah dibuat."""

@mcp.tool()
def affiliate_cartoon_script(product: str, audience: str = "pemula", duration_seconds: int = 30, key_benefit: str = "") -> str:
    """Write a friendly cartoon-style affiliate short with a transparent product mention."""
    return f"""Buat naskah video affiliate kartun 2D berbahasa Indonesia untuk produk: {product}.
Target penonton: {audience}. Durasi: {max(10, min(int(duration_seconds), 90))} detik. Manfaat utama (jika ada): {key_benefit or 'jangan mengarang; gunakan placeholder bila belum diketahui'}.
Susun hook 2 detik, masalah sehari-hari, produk diperkenalkan secara natural, manfaat yang bisa diverifikasi, ajakan cek detail produk. Sertakan dialog/narasi, arahan ekspresi dan gerakan karakter, prompt gambar, prompt video, subtitle, caption, dan disclosure bahwa ini konten affiliate bila relevan. Jangan membuat klaim kesehatan/hasil yang tidak terbukti."""

@mcp.tool()
def production_checklist() -> str:
    """Return a beginner-friendly checklist for turning prompts into a finished short video."""
    return """CHECKLIST LANGKAH KECIL ANIMATION STUDIO\n1. Masukkan ide ke create_animation_package.\n2. Simpan Character Bible sebagai acuan tetap.\n3. Buat gambar/klip memakai prompt pada generator pilihanmu.\n4. Jika generator mendukung satu prompt video, gunakan make_one_prompt_video.\n5. Tambahkan voiceover dan subtitle.\n6. Susun dalam format 9:16, cek ejaan dan konsistensi karakter.\n7. Ekspor 1080x1920 bila tersedia.\nCatatan: MCP ini menulis naskah dan prompt. Render gambar/video memerlukan aplikasi atau API generator terpisah."""

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
