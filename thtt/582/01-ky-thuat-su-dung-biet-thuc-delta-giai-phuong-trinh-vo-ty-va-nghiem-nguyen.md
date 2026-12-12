---
layout: thtt_article
title: "Một số kỹ thuật sử dụng biệt thức Delta để giải phương trình vô tỷ và phương trình nghiệm nguyên"
slug: "ky-thuat-su-dung-biet-thuc-delta-giai-phuong-trinh-vo-ty-va-nghiem-nguyen"
section: "Dành cho Trung học Cơ sở"
author: "Vũ Duy Đĩnh (GV THCS Phú Thái, xã Phú Thái, Hải Phòng)"
issue: 582
month: 12
year: 2025
magazine_pages: "1–7"
pages: "1–7"
lang: vi
permalink: /thtt/582/ky-thuat-su-dung-biet-thuc-delta-giai-phuong-trinh-vo-ty-va-nghiem-nguyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

## 1. Kỹ thuật sử dụng biệt thức Delta để giải phương trình vô tỉ

Một số phương trình vô tỉ hay nhưng rất khó. Nếu không có một phương pháp khoa học thì rất khó giải quyết được dạng toán này. Chính vì thế việc mày mò biến đổi nhằm đưa phương trình vô tỉ về dạng phương trình tích sẽ dễ dàng giải quyết hơn.

**Bài toán 1.** *Giải phương trình:* $$3x^2 + 2\sqrt{x^2 + 3} = 4x + 3$$.

**Phân tích.** Viết lại thành $$-3x^2 - 2\sqrt{x^2+3} + 4x + 3 = 0 \Leftrightarrow x^2 + 3 - 2\sqrt{x^2+3} - 4x^2 + 4x = 0$$. Coi đây là phương trình bậc hai ẩn $$\sqrt{x^2+3}$$, ta có:

$$\Delta'_{\sqrt{x^2+3}} = (-1)^2 - 1 \cdot (-4x^2 + 4x) = 4x^2 - 4x + 1 = (2x - 1)^2.$$

Vậy $$\sqrt{x^2+3} = 2x$$ hoặc $$\sqrt{x^2+3} = 2 - 2x$$, do đó phương trình biến đổi thành $$(\sqrt{x^2+3} - 2x)(\sqrt{x^2+3} + 2x - 2) = 0$$.

**Lời giải.** Điều kiện: $$x \in \mathbb{R}$$.

$$\begin{aligned}
3x^2 + 2\sqrt{x^2+3} = 4x + 3 &\Leftrightarrow -3x^2 - 2\sqrt{x^2+3} + 4x + 3 = 0 \\
&\Leftrightarrow x^2 + 3 - 2x\sqrt{x^2+3} + 2x\sqrt{x^2+3} - 4x^2 - 2\sqrt{x^2+3} + 4x = 0 \\
&\Leftrightarrow (\sqrt{x^2+3} - 2x)(\sqrt{x^2+3} + 2x - 2) = 0.
\end{aligned}$$

- TH1: $$\sqrt{x^2+3} = 2x$$ (ĐK: $$x \ge 0$$) $$\Leftrightarrow x^2+3 = 4x^2 \Leftrightarrow x^2 = 1 \Leftrightarrow x = 1$$ (thoả mãn) hoặc $$x = -1$$ (loại).
- TH2: $$\sqrt{x^2+3} = 2 - 2x$$ (ĐK: $$x \le 1$$) $$\Leftrightarrow 3x^2 - 8x + 1 = 0 \Leftrightarrow x = \dfrac{4-\sqrt{13}}{3}$$ (thoả mãn) hoặc $$x = \dfrac{4+\sqrt{13}}{3}$$ (loại).

Vậy phương trình có hai nghiệm $$x = 1$$ và $$x = \dfrac{4 - \sqrt{13}}{3}$$.

**Bài toán 2.** *Giải phương trình:* $$7x^2 + 2x\sqrt{x^2 + x + 2} - 13x + 2 = 0$$.

**Phân tích.** Viết lại $$-7x^2 - 2x\sqrt{x^2+x+2} + 13x - 2 = 0 \Leftrightarrow x^2+x+2 - 2x\sqrt{x^2+x+2} - 8x^2 + 12x - 4 = 0$$. Coi là phương trình bậc hai ẩn $$\sqrt{x^2+x+2}$$:

$$\Delta_{\sqrt{x^2+x+2}} = (-2x)^2 - 4(-8x^2 + 12x - 4) = 36x^2 - 48x + 16 = (6x - 4)^2.$$

Do đó phương trình trở thành $$(\sqrt{x^2+x+2} - 4x + 2)(\sqrt{x^2+x+2} + 2x - 2) = 0$$.

**Lời giải.** Điều kiện: $$x \in \mathbb{R}$$.
- TH1: $$\sqrt{x^2+x+2} = 2 - 2x$$ ($$x \le 1$$) $$\Leftrightarrow 3x^2 - 9x + 2 = 0 \Leftrightarrow x = \dfrac{9-\sqrt{57}}{6}$$ (thoả mãn).
- TH2: $$\sqrt{x^2+x+2} = 4x - 2$$ ($$x \ge \dfrac{1}{2}$$) $$\Leftrightarrow 15x^2 - 17x + 2 = 0 \Leftrightarrow x = 1$$ (thoả mãn).

Vậy phương trình có hai nghiệm $$x = 1$$ và $$x = \dfrac{9-\sqrt{57}}{6}$$.

**Bài toán 3 (Đề chọn HSG TP. Hải Dương năm học 2022–2023).** *Giải phương trình:* $$2x^2 + 6x + 5 = (2x+5)(\sqrt{x^2+3x+4} - 1)$$.

**Phân tích.** Biến đổi thành $$x^2 + 3x + 4 - (2x+5)\sqrt{x^2+3x+4} + x^2 + 5x + 6 = 0$$. Biệt thức $$\Delta = (2x+5)^2 - 4(x^2+5x+6) = 1^2$$. Do đó:

$$(\sqrt{x^2+3x+4} - x - 3)(\sqrt{x^2+3x+4} - x - 2) = 0.$$

**Lời giải.**
- TH1: $$\sqrt{x^2+3x+4} = x + 3$$ ($$x \ge -3$$) $$\Leftrightarrow 3x = -5 \Leftrightarrow x = -\dfrac{5}{3}$$ (thoả mãn).
- TH2: $$\sqrt{x^2+3x+4} = x + 2$$ ($$x \ge -2$$) $$\Leftrightarrow x = 0$$ (thoả mãn).

Vậy phương trình có nghiệm $$x = -\dfrac{5}{3}$$ và $$x = 0$$.

**Bài toán 4.** *Giải phương trình:* $$x^2 + 5x - 1 - (x-2)\sqrt{3x^2+2} = 0$$.

**Phân tích.** Biến đổi thành $$3x^2 + 2 - (x-2)\sqrt{3x^2+2} - 2x^2 + 5x - 3 = 0$$. Ta có $$\Delta = (x-2)^2 - 4(-2x^2+5x-3) = (3x-4)^2$$. Suy ra:

$$(\sqrt{3x^2+2} + x - 1)(\sqrt{3x^2+2} - 2x + 3) = 0.$$

**Lời giải.**
- TH1: $$\sqrt{3x^2+2} = -x + 1$$ ($$x \le 1$$) $$\Leftrightarrow 2x^2 + 2x + 1 = 0$$ (vô nghiệm).
- TH2: $$\sqrt{3x^2+2} = 2x - 3$$ ($$x \ge \dfrac{3}{2}$$) $$\Leftrightarrow x^2 - 12x + 7 = 0 \Leftrightarrow x = 6 + \sqrt{29}$$ (thoả mãn).

Vậy phương trình có nghiệm $$x = 6 + \sqrt{29}$$.

**Bài toán 5.** *Giải phương trình:* $$9x^2 + 8x + 2\sqrt{x^2+1} - 2 = 0$$.

**Phân tích.** Đổi dấu và tách thành $$3(x^2+1) - 2\sqrt{x^2+1} - 12x^2 - 8x - 1 = 0$$. Có $$\Delta' = (-1)^2 - 3(-12x^2-8x-1) = (6x+2)^2$$. Suy ra:

$$(\sqrt{x^2+1} - 2x - 1)(3\sqrt{x^2+1} + 6x + 1) = 0.$$

**Lời giải.**
- TH1: $$\sqrt{x^2+1} = 2x + 1$$ ($$x \ge -\dfrac{1}{2}$$) $$\Leftrightarrow 3x^2 + 4x = 0 \Leftrightarrow x = 0$$ (thoả mãn).
- TH2: $$3\sqrt{x^2+1} = -6x - 1$$ ($$x \le -\dfrac{1}{6}$$) $$\Leftrightarrow 27x^2 + 12x - 8 = 0 \Leftrightarrow x = \dfrac{-2 - 2\sqrt{7}}{9}$$ (thoả mãn).

Vậy phương trình có hai nghiệm $$x = 0$$ và $$x = \dfrac{-2 - 2\sqrt{7}}{9}$$.

**Bài toán 6.** *Giải phương trình:* $$(x+3)\sqrt{48 - x^2 - 8x} = x - 24$$.

**Lời giải.** Điều kiện: $$-12 \le x \le 4$$. Nhân hai vế với $$2$$:

$$-x^2 - 8x + 48 + 2(x+3)\sqrt{48 - x^2 - 8x} + x^2 + 6x = 0.$$

Đặt $$t = \sqrt{48 - x^2 - 8x} \ge 0$$, ta có $$t^2 + 2(x+3)t + x^2 + 6x = 0 \Leftrightarrow (t+x)(t+x+6) = 0$$.
- Nếu $$t = -x$$ ($$x \le 0$$) $$\Leftrightarrow x^2 + 4x - 24 = 0 \Leftrightarrow x = -2 - 2\sqrt{7}$$ (thoả mãn).
- Nếu $$t = -x - 6$$ ($$x \le -6$$) $$\Leftrightarrow x^2 + 10x - 6 = 0 \Leftrightarrow x = -5 - \sqrt{31}$$ (thoả mãn).

Vậy nghiệm của phương trình là $$x = -2 - 2\sqrt{7}$$ và $$x = -5 - \sqrt{31}$$.

**Bài toán 7.** *Giải phương trình:* $$x^4 - 2\sqrt{3}x^2 + x + 3 - \sqrt{3} = 0$$.

**Lời giải.** Viết lại theo ẩn $$\sqrt{3}$$: $$3 - (2x^2+1)\sqrt{3} + (x^4 + x) = 0$$. Có $$\Delta = (2x^2+1)^2 - 4(x^4+x) = (2x-1)^2$$. Suy ra $$x^2 + x - \sqrt{3} = 0$$ hoặc $$x^2 - x + 1 - \sqrt{3} = 0$$. Vậy phương trình có $$4$$ nghiệm:

$$x_{1,2} = \frac{-1 \pm \sqrt{1 + 4\sqrt{3}}}{2} \quad \text{và} \quad x_{3,4} = \frac{1 \pm \sqrt{4\sqrt{3} - 3}}{2}.$$

### Bài tập tương tự (Phần 1)

**Bài 1.** Giải phương trình: $$8x^2 + 3x + (4x^2 + x - 2)\sqrt{x+4} = 4$$.

**Bài 2.** Giải các phương trình:
1) $$x^2 + 1 - (x+1)\sqrt{x^2 - 2x + 3} = 0$$;
2) $$2\sqrt{2x+4} + 4\sqrt{2-x} = \sqrt{9x^2+16}$$;
3) $$(2x+7)\sqrt{2x+7} = x^2 + 9x + 7$$;
4) $$10x^2 - 9x - 8x\sqrt{2x^2 - 3x + 1} + 3 = 0$$;
5) $$x^3 + 6x^2 - 2x + 3 - (5x-1)\sqrt{x^3+3} = 0$$;
6) $$4\sqrt{x+1} - 1 = 3x + 2\sqrt{1-x} + \sqrt{1-x^2}$$.

## 2. Kỹ thuật sử dụng biệt thức Delta để giải phương trình nghiệm nguyên

**Bài toán 1.** *Tìm các số nguyên $$x, y$$ thỏa mãn:* $$x^2 + 3xy + 2y^2 - x - y + 3 = 0$$.

**Phân tích.** Viết lại $$x^2 + x(3y-1) + 2y^2 - y = -3$$. Xét phương trình $$x^2 + x(3y-1) + 2y^2 - y + k = 0$$ có $$\Delta_x = (3y-1)^2 - 4(2y^2-y+k) = (y-1)^2 - 4k$$. Chọn $$k = 0$$ ta được $$\Delta_x = (y-1)^2$$, suy ra hai nghiệm $$x = -y$$ và $$x = -2y + 1$$. Do đó:

$$(x+y)(x+2y-1) = -3.$$

Đến đây việc giải phương trình ước số là đơn giản.

**Bài toán 2.** *Tìm các số nguyên $$x, y$$ thỏa mãn:* $$x^2 + 3xy + 2y^2 + 3x + 5y = 15$$.

**Phân tích.** Xét $$x^2 + x(3y+3) + 2y^2 + 5y + k = 0$$ có $$\Delta_x = (y-1)^2 + 8 - 4k$$. Chọn $$k = 2$$ được $$\Delta_x = (y-1)^2$$, hai nghiệm $$x = -y - 2$$ và $$x = -2y - 1$$. Suy ra $$(x+y+2)(x+2y+1) = 17$$.

**Bài toán 3.** *Tìm tất cả các số nguyên tố $$p$$ sao cho $$\dfrac{p^2 - p - 2}{2}$$ là lập phương của một số tự nhiên.*

**Lời giải.** Ta cần tìm $$a \in \mathbb{N}$$ sao cho $$p(p-1) = 2(a+1)(a^2-a+1)$$.
- Nếu $$p = 2$$ thì $$a = 0$$ (thoả mãn).
- Nếu $$p > 2$$ thì $$a+1 \vdots p$$ hoặc $$a^2-a+1 \vdots p$$.
  - TH1: $$a+1 \vdots p$$, mà $$p > a$$ nên $$p = a+1$$. Thay vào được $$a = 2(a^2-a+1) \Leftrightarrow 2a^2 - 3a + 2 = 0$$ (vô nghiệm).
  - TH2: $$a^2-a+1 = kp$$ ($$k \in \mathbb{N}^*$$) $$(*)$$. Khi đó $$p = 2k(a+1) + 1$$ $$(**)$$. Từ $$(*)$$ và $$(**)$$ có $$a^2 - (2k^2+1)a + 1 - 2k^2 - k = 0$$, với $$\Delta = 4k^4 + 12k^2 + 4k - 3$$. Do $$(2k^2+2)^2 < \Delta < (2k^2+4)^2$$ nên $$\Delta = (2k^2+3)^2 \Rightarrow k = 3 \Rightarrow a = 20 \Rightarrow p = 127$$.

Vậy $$p \in \{2; 127\}$$.

**Bài toán 4 (Câu 4b, đề thi HSG Toán 9 cấp TP. Đà Nẵng, năm học 2024–2025).** *Cho các số nguyên $$x, y, z$$ thỏa mãn $$x^2 - 3y^2 - z^2 = xy + 3xz - 8yz$$. Chứng minh rằng $$5x + 19y + 15z \vdots 44$$.*

**Lời giải.** Viết lại thành $$x^2 - (y+3z)x - (3y^2 + z^2 - 8yz) = 0$$. Coi là phương trình bậc hai ẩn $$x$$, ta có:

$$\Delta_x = (y+3z)^2 + 4(3y^2 + z^2 - 8yz) = 13y^2 + 13z^2 - 26yz = 13(y-z)^2.$$

Vì $$x, y, z$$ nguyên nên $$\Delta_x$$ phải là số chính phương, mà $$13$$ không là số chính phương nên $$(y-z)^2 = 0 \Rightarrow y = z$$. Khi đó $$\Delta_x = 0$$ và $$x = \dfrac{y+3z}{2} = 2z$$. Lúc đó $$5x + 19y + 15z = 10z + 19z + 15z = 44z \vdots 44$$ (đpcm).

### Bài tập tương tự (Phần 2)

Tìm số nguyên $$x, y$$ thỏa mãn:
1) $$y^2 - xy + 2y - 5x - 6 = 0$$ *(Kết quả: $$(y+5)(x-y+3) = 9$$)*
2) $$3y^2 + xy + 2x + y = 17$$ *(Kết quả: $$(y+2)(x+3y-5) = 7$$)*
3) $$2x^2 - xy + 9x - 3y + 4 = 0$$ *(Kết quả: $$(x+3)(2x-y+3) = 5$$)*
4) $$x^2 - xy - 2y^2 + x + y - 5 = 0$$ *(Kết quả: $$(x+y)(x-2y+1) = 5$$)*
5) $$3x^2 + y^2 + 4xy + 2x = 20$$ *(Kết quả: $$(x+y+1)(3x+y-1) = 19$$)*
6) $$2x^2 + 6y^2 + 7xy - x - y = 6$$ *(Kết quả: $$(2x+3y+1)(x+2y-1) = 5$$)*
7) $$2x^2 - y^2 - xy + 8y + x = 22$$ *(Kết quả: $$(x-y+3)(2x+y-5) = 7$$)*
