---
layout: thtt_article
title: "Giải đáp «Ai đúng? Ai sai? Vì sao?» & «Một bài toán tình cờ»"
slug: "14-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kính Hiển Vi, Nguyễn Trọng Thọ"
issue: 460
month: "10"
year: 2015
magazine_pages: "39"
pages: "39"
lang: vi
permalink: /thtt/460/14-sai-lam-o-dau/
---

## Giải đáp: Ai đúng? Ai sai? Vì sao?
*(Đề đăng trên TH&TT số 456, tháng 6 năm 2015)*

Đề bài yêu cầu tính $\sin 2a,\; \cos 2a,\; \tan 2a$ biết:

$$\sin a + \cos a = \frac{1}{2} \quad \text{và} \quad \frac{3\pi}{4} < a < \pi \quad (\text{trên báo in } \frac{3\pi}{4} < a < 2\pi).$$

**Phân tích.** Với $\dfrac{3\pi}{4} < a < \pi$ (góc phần tư thứ II, phía sau $\frac{3\pi}{4}$), ta có:

$$\begin{cases} 0 < \sin a < \dfrac{\sqrt{2}}{2}, \\[6pt] -1 < \cos a < -\dfrac{\sqrt{2}}{2} \end{cases} \implies \sin a + \cos a < 0 < \frac{1}{2}.$$

Điều này chứng tỏ **không tồn tại** góc $a$ thỏa mãn giả thiết, do đó không tồn tại các giá trị $\sin 2a,\; \cos 2a,\; \tan 2a$ theo yêu cầu đề bài.

**Nhận xét:**
1. Lời giải của cả ba bạn Đông, Xuân, Thanh đều sai. Trong lôgic mệnh đề, khi mệnh đề giả thiết $A$ sai thì mệnh đề kéo theo $A \Rightarrow B$ luôn đúng bất kể $B$ đúng hay sai. Vì vậy khi kiểm tra lời giải một bài toán, trước hết phải kiểm tra xem giả thiết có mâu thuẫn hay không rồi mới kiểm tra các bước biến đổi.
2. Tuyên dương các bạn đã phát hiện ra sai lầm: Trịnh Tuấn Giang (Nam Định), Dương Hồng Sơn và Nguyễn Mạnh Hiệp (Hưng Yên), Ngô Văn Kháng (Bắc Ninh), Đinh Văn Anh (Hà Nội), Hoàng Công Minh (Cà Mau).

*KÍNH HIỂN VI*

---

## Một bài toán tình cờ

Trong một lần xem vở của một học sinh vừa trải qua kỳ thi THPT Quốc gia năm 2015, tôi bắt gặp bài toán và lời giải sau:

**Bài toán.** Giải phương trình:

$$2\tan 2x + 2\sin 2x = 3\cot x. \tag{*}$$

**Lời giải (trong vở học sinh).** Điều kiện xác định:

$$\begin{cases} \cos 2x \ne 0 \\ \sin x \ne 0 \end{cases} \iff \begin{cases} x \ne m\pi, \\ x \ne \dfrac{\pi}{4} + \dfrac{n\pi}{2} \end{cases} \quad (m, n \in \mathbb{Z}).$$

Đặt $\tan x = t$, suy ra $\tan 2x = \dfrac{2t}{1 - t^2},\; \sin 2x = \dfrac{2t}{1 + t^2},\; \cot x = \dfrac{1}{t}$. Phương trình $(*)$ trở thành:

$$2\cdot\frac{2t}{1 - t^2} + 2\cdot\frac{2t}{1 + t^2} = \frac{3}{t}.$$

Quy đồng và khử mẫu thu được:

$$3t^4 + 8t^2 - 3 = 0 \iff t = \pm\frac{1}{\sqrt{3}}.$$

Với $t = \pm\dfrac{1}{\sqrt{3}}$ suy ra $\tan x = \pm\dfrac{1}{\sqrt{3}} \iff x = \pm\dfrac{\pi}{6} + k\pi,\; k \in \mathbb{Z}$ (thỏa mãn ĐKXĐ).

Vậy nghiệm của phương trình đã cho là $x = \pm\dfrac{\pi}{6} + k\pi,\; k \in \mathbb{Z}$.

*Các em có nhất trí với lời giải trên hay không?* *(Gợi ý kiểm tra: khi đặt $t = \tan x$ cần xét riêng trường hợp $\cos x = 0 \iff x = \dfrac{\pi}{2} + k\pi$, vốn vẫn thỏa mãn ĐKXĐ của $(*)$!)*

*NGUYỄN TRỌNG THỌ (GV THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)*
