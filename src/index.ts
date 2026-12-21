
import { McpServer } from "@modelcontextprotocol/server";
import { createMcpHandler } from "agents/mcp/server";
import { z } from "zod";

const STYLE =
  "flat 2D cartoon animation, clean bold outlines, warm expressive characters, consistent character design, family-friendly, vertical 9:16";

function createServer() {
  const server = new McpServer({
    name: "Langkah Kecil Animation Studio",
    version: "1.0.0",
  });

  server.registerTool(
    "create_animation_package",
    {
      description: "Membuat paket cerita kartun lengkap dengan storyboard, karakter, narasi, dan prompt.",
      inputSchema: {
        idea: z.string(),
        duration_seconds: z.number().optional(),
        mood: z.string().optional(),
        audience: z.string().optional(),
        include_voiceover: z.boolean().optional(),
      },
    },
    async ({ idea, duration_seconds, mood, audience, include_voiceover }) => {
      const duration = Math.max(15, Math.min(duration_seconds ?? 60, 180));
      const scenes = Math.max(3, Math.min(8, Math.round(duration / 12)));
      const perScene = Math.round(duration / scenes);

      return {
        content: [{
          type: "text",
          text: `Buat paket produksi kartun 2D berbahasa Indonesia.

IDE: ${idea}
DURASI: ${duration} detik
SUASANA: ${mood ?? "inspiratif"}
PENONTON: ${audience ?? "umum"}
NARASI: ${include_voiceover === false ? "Tidak perlu" : "Sertakan"}

GAYA: ${STYLE}

Susun:
1. Judul menarik dan pesan utama.
2. Character Bible lengkap.
3. Cerita awal, konflik, klimaks, akhir.
4. Storyboard ${scenes} adegan, masing-masing sekitar ${perScene} detik.
5. Prompt gambar dan gerakan setiap adegan.
6. Naskah narasi dan dialog.
7. Subtitle, efek suara, dan musik.
8. Catatan editing vertikal 9:16.
9. Caption, hashtag, dan ajakan bertindak.

Buat hook kuat pada 2 detik pertama. Jaga karakter tetap konsisten.`,
        }],
      };
    }
  );

  server.registerTool(
    "build_character_bible",
    {
      description: "Membuat panduan karakter kartun agar tampil konsisten.",
      inputSchema: {
        character_description: z.string(),
        art_style: z.string().optional(),
      },
    },
    async ({ character_description, art_style }) => ({
      content: [{
        type: "text",
        text: `Buat Character Bible dari deskripsi: ${character_description}
Gaya: ${art_style ?? "flat 2D cartoon"}

Sertakan nama, wajah, tubuh, rambut, pakaian, warna HEX, kepribadian, ekspresi, pose, detail yang tidak boleh berubah, negative prompt, dan prompt turnaround tampak depan, samping, belakang.`,
      }],
    })
  );

  server.registerTool(
    "make_scene_prompts",
    {
      description: "Membuat prompt gambar dan video untuk adegan kartun.",
      inputSchema: {
        scene_description: z.string(),
        character_bible: z.string(),
        number_of_variations: z.number().optional(),
      },
    },
    async ({ scene_description, character_bible, number_of_variations }) => ({
      content: [{
        type: "text",
        text: `Buat ${Math.max(1, Math.min(number_of_variations ?? 3, 5))} variasi prompt.

ADEGAN: ${scene_description}
PANDUAN KARAKTER: ${character_bible}
GAYA: ${STYLE}

Untuk setiap variasi sertakan prompt gambar, gerakan, kamera, durasi 5-8 detik, negative prompt, dan kesinambungan karakter.`,
      }],
    })
  );

  server.registerTool(
    "make_one_prompt_video",
    {
      description: "Membuat satu prompt video utuh tanpa perlu mengedit klip satu per satu.",
      inputSchema: {
        idea: z.string(),
        duration_seconds: z.number().optional(),
        product_or_subject: z.string().optional(),
      },
    },
    async ({ idea, duration_seconds, product_or_subject }) => ({
      content: [{
        type: "text",
        text: `Buat SATU prompt video berkesinambungan, bukan banyak klip.

IDE: ${idea}
SUBJEK: ${product_or_subject ?? "Sesuai ide"}
DURASI: ${Math.max(5, Math.min(duration_seconds ?? 120, 180))} detik
FORMAT: Vertikal 9:16
GAYA: ${STYLE}

Buat satu paragraf prompt final dengan aksi natural, kamera stabil, ekspresi jelas, pencahayaan konsisten, dan akhir rapi. Tambahkan negative prompt.`,
      }],
    })
  );

  server.registerTool(
    "affiliate_cartoon_script",
    {
      description: "Membuat naskah video affiliate kartun 2D.",
      inputSchema: {
        product: z.string(),
        audience: z.string().optional(),
        duration_seconds: z.number().optional(),
        key_benefit: z.string().optional(),
      },
    },
    async ({ product, audience, duration_seconds, key_benefit }) => ({
      content: [{
        type: "text",
        text: `Buat naskah affiliate kartun 2D bahasa Indonesia.

PRODUK: ${product}
PENONTON: ${audience ?? "pemula"}
DURASI: ${Math.max(10, Math.min(duration_seconds ?? 30, 90))} detik
MANFAAT: ${key_benefit || "Jangan mengarang manfaat."}
GAYA: ${STYLE}

Susun hook, masalah sehari-hari, pengenalan produk, dialog, narasi, gerakan karakter, prompt gambar, prompt video, subtitle, caption, hashtag, dan ajakan cek produk. Hindari klaim yang tidak terbukti. Sertakan disclosure affiliate.`,
      }],
    })
  );

  server.registerTool(
    "production_checklist",
    {
      description: "Memberikan checklist pemula untuk produksi video kartun.",
      inputSchema: {},
    },
    async () => ({
      content: [{
        type: "text",
        text: `CHECKLIST LANGKAH KECIL ANIMATION STUDIO

1. Masukkan ide cerita.
2. Buat Character Bible.
3. Siapkan gambar atau video dari prompt.
4. Gunakan satu prompt video jika ingin video utuh.
5. Tambahkan narasi dan subtitle.
6. Periksa konsistensi karakter.
7. Ekspor format vertikal 9:16.

Catatan: Server ini membuat naskah dan prompt, bukan merender video.`,
      }],
    })
  );

  return server;
}

export default {
  fetch(request: Request, env: unknown, ctx: ExecutionContext) {
    return createMcpHandler(createServer)(request, env, ctx);
  },
};
