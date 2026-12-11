---
layout: thtt_article
title: "Sáng tạo và chứng minh các hệ thức lượng giác trong tam giác nhờ phép biến đổi tuyến tính góc (Tiếp theo kì trước)"
slug: "08-sang-tao-chung-minh-he-thuc-luong-giac-tiep-theo"
section: "Bạn đọc tìm tòi"
author: "Lê Thị Thu Huyền, Phùng Thị Oanh, Tạ Duy Phượng"
issue: 406
month: "04"
year: 2011
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/406/08-sang-tao-chung-minh-he-thuc-luong-giac-tiep-theo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/406/photos/header-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Tiếp nối Mệnh đề 1 và Mệnh đề 2 ở kì trước (số 405) xét tam giác bất kì, phần này trình bày các phép biến đổi tuyến tính góc áp dụng cho **các tam giác đặc biệt** (nhọn, tù, vuông).

### Mệnh đề 3 (Tam giác nhọn)

**Mệnh đề 3.** *Nếu tam giác $ABC$ nhọn thì $A_1 = \pi - 2A, B_1 = \pi - 2B, C_1 = \pi - 2C$ cũng là ba góc của một tam giác $A_1B_1C_1$ bất kì.*

**Nhận xét 3.1.** Vì $\sin A_1 = \sin 2A$, từ hệ thức chứa $\sin A_1, \sin B_1, \sin C_1$ đúng cho mọi tam giác $A_1B_1C_1$, ta suy ra hệ thức chứa $\sin 2A, \sin 2B, \sin 2C$ đúng cho tam giác nhọn $ABC$.

**Bài 10.1.** *Trong mọi tam giác $ABC$ ta có $\sin 2A + \sin 2B + \sin 2C \le \sin A + \sin B + \sin C$ $(10)$.*

**Chứng minh.** Biến đổi được $\sin 2A + \sin 2B + \sin 2C = 4\sin A\sin B\sin C = 32\sin\frac{A}{2}\cos\frac{A}{2}\sin\frac{B}{2}\cos\frac{B}{2}\sin\frac{C}{2}\cos\frac{C}{2}$ và $\sin A + \sin B + \sin C = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}$. Vậy $(10) \Leftrightarrow \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}$ (đúng theo Bài 5.2). $\square$

**Bài 10.2.** *Với mọi tam giác nhọn $ABC$: $\sin 2A + \sin 2B + \sin 2C + \sin 4A + \sin 4B + \sin 4C \ge 0$.*

**Chứng minh.** Áp dụng $(10)$ cho $A_1B_1C_1$ với $A_1 = \pi - 2A, B_1 = \pi - 2B, C_1 = \pi - 2C$: vế trái bằng $(\sin A_1 + \sin B_1 + \sin C_1) - (\sin 2A_1 + \sin 2B_1 + \sin 2C_1) \ge 0$. $\square$

**Bài 11.** *Cho tam giác nhọn $ABC$. Chứng minh $0 < \sin 2A + \sin 2B + \sin 2C \le \dfrac{3\sqrt{3}}{2}$.*

**Chứng minh.** Áp dụng Bài 4.1 cho $A_1B_1C_1$: $\sin 2A + \sin 2B + \sin 2C = \sin A_1 + \sin B_1 + \sin C_1 \le \dfrac{3\sqrt{3}}{2}$. $\square$

### Mệnh đề 4 & Mệnh đề 5 (Tam giác tù)

**Mệnh đề 4.** *Với tam giác $ABC$ bất kì, các góc $A_2 = \dfrac{A}{2}, B_2 = \dfrac{B}{2}, C_2 = \dfrac{\pi + C}{2}$ là ba góc của tam giác tù $A_2B_2C_2$ ($C_2 > \dfrac{\pi}{2}$).*

**Bài 12.** *Với mọi tam giác $ABC$: $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \cos\dfrac{C}{2} \ge \sin A + \sin B - \sin C$.*

**Chứng minh.** Đặt $A_2 = \dfrac{A}{2}, B_2 = \dfrac{B}{2}, C_2 = \dfrac{\pi + C}{2}$ rồi áp dụng BĐT $(10)$ cho $\triangle A_2B_2C_2$, thu được ngay đpcm. $\square$

**Mệnh đề 5.** *Nếu $ABC$ là tam giác tù ($C > \dfrac{\pi}{2}$) thì $A_3 = 2A, B_3 = 2B, C_3 = 2C - \pi$ là ba góc của tam giác $A_3B_3C_3$ bất kì.*

Cho tam giác $ABC$ tù ($C > \dfrac{\pi}{2}$), đặt $A_3 = 2A, B_3 = 2B, C_3 = 2C - \pi$, ta chứng minh tức thì các kết quả sau:

- **Bài 13.** $\cos A + \cos B + \sin C = \cos\dfrac{A_3}{2} + \cos\dfrac{B_3}{2} + \cos\dfrac{C_3}{2} \le \dfrac{3\sqrt{3}}{2}$ (theo Bài 4.2). $\square$
- **Bài 14.** $1 < \sin A + \sin B - \cos C = \sin\dfrac{A_3}{2} + \sin\dfrac{B_3}{2} + \sin\dfrac{C_3}{2} \le \dfrac{3}{2}$ (theo Bài 7.2). $\square$
- **Bài 15.** $\dfrac{3}{4} \le \sin^2 A + \sin^2 B + \cos^2 C = \dfrac{3 - (\cos A_3 + \cos B_3 + \cos C_3)}{2} < 1$ (theo Bài 7.1). $\square$
- **Bài 16.** $-\dfrac{1}{8} \le \cos 2A \cos 2B \cos 2C = -\cos A_3\cos B_3\cos C_3 < 1$ (theo Bài 5.1). $\square$

### Mệnh đề 6a & 6b

**Mệnh đề 6a.** *Nếu $\triangle ABC$ nhọn (hoặc vuông tại $C$) thì $A_4 = \dfrac{\pi}{2} - A, B_4 = \dfrac{\pi}{2} - B, C_4 = \pi - C$ là ba góc của tam giác tù (hoặc vuông tại $C_4$) $A_4B_4C_4$.*

**Mệnh đề 6b.** *Nếu $\triangle ABC$ tù (hoặc vuông) tại $C$ thì $A_4 = \dfrac{\pi}{2} - A, B_4 = \dfrac{\pi}{2} - B, C_4 = \pi - C$ là ba góc của tam giác nhọn (hoặc vuông tại $C_4$) $A_4B_4C_4$.*

Áp dụng phép biến đổi $(A_4, B_4, C_4)$, ta chứng minh gọn các bài sau:

- **Bài 17.** ($\triangle ABC$ nhọn): $0 < \cos A\cos B\sin C = \sin A_4\sin B_4\sin C_4 \le \dfrac{3\sqrt{3}}{8}$ (theo Bài 6.1). $\square$
- **Bài 18.** ($A, B < \dfrac{\pi}{2}$): $\cos A + \cos B + \sin C = \sin A_4 + \sin B_4 + \sin C_4 \le \dfrac{3\sqrt{3}}{2}$ (theo Bài 4.1; *chú thích:* đề in nhầm $\frac{3\sqrt{3}}{8}$ nhưng chứng minh ghi đúng $\frac{3\sqrt{3}}{2}$). $\square$
- **Bài 19.** ($A, B < \dfrac{\pi}{2}$): $2 < \cos^2 A + \cos^2 B + \sin^2 C = \sin^2 A_4 + \sin^2 B_4 + \sin^2 C_4 \le \dfrac{9}{4}$ (theo Bài 8.1). $\square$
- **Bài 20.** ($C > \dfrac{\pi}{2}$): $-\dfrac{1}{8} \le \sin A\sin B\cos C = -\cos A_4\cos B_4\cos C_4 < 0$ (theo Bài 5.1). $\square$
- **Bài 21.** ($C > \dfrac{\pi}{2}$): $\cot A + \cot B - \tan C = \tan A_4 + \tan B_4 + \tan C_4 \ge 3\sqrt{3}$ (theo Bài 3.1). $\square$

**Kết luận.** Phép biến đổi tuyến tính góc cung cấp một cách tiếp cận nhất quán, giúp phân loại hệ thức lượng giác trong tam giác, chứng minh nhanh mà không cần biến đổi cồng kềnh, đồng thời mở ra nguồn sáng tạo phong phú cho giảng dạy và bồi dưỡng học sinh giỏi.
