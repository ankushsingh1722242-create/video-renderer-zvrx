            await asyncio.to_thread(run, [
                "ffmpeg", "-y", "-threads", "1",
                "-loop", "1", "-framerate", "30", "-i", img, "-i", aud,
                "-af", "apad=pad_dur=0.4",
                "-c:v", "libx264", "-tune", "stillimage", "-preset", "ultrafast",
                "-threads", "1", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2",
                "-shortest", out,
            ])
