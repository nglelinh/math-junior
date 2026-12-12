---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay (Giải bài toán 94 – Đề bài toán 96)"
slug: "du-lich-the-gioi-qua-cac-bai-toan-hay-94-96"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng – Khánh Hữu"
issue: 566
month: 8
year: 2024
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/566/du-lich-the-gioi-qua-cac-bai-toan-hay-94-96/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## BÀI TOÁN 94 (IMO, 1974)

*Cho tam giác $ABC$. Chứng minh rằng điều kiện cần và đủ để trên đoạn $AB$ tồn tại một điểm $D$ sao cho độ dài $CD$ là trung bình nhân của các độ dài $AD$ và $BD$ là*
$$\sin A \cdot \sin B \le \sin^2\frac{C}{2}.$$

### Lời giải

**Cách 1** *(của Nguyễn Quốc Thắng)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-11-1.svg' | relative_url }}" alt="Bài toán 94 — Cách 1">
</figure>

Trong hai góc $A, B$ của $\triangle ABC$ phải có ít nhất một góc nhọn, giả sử $\widehat{A} < 90^\circ$. Đặt $AB = c, BC = a, CA = b$. Lấy điểm $D$ tùy ý trên cạnh $AB$ và đặt $AD = x, DB = c - x$ ($0 \le x \le c$). Điều kiện đầu bài tương đương với:
$$2R\sin A \cdot 2R\sin B \le \left(2R\sin\frac{C}{2}\right)^2 \quad (1) \Leftrightarrow ab \le \frac{c^2}{4\cos^2\dfrac{C}{2} } \Leftrightarrow c^2 \ge 4ab\cos^2\frac{C}{2} = ab(2 + 2\cos C)$$
$$\Leftrightarrow 2c^2 \ge a^2 + b^2 - 2ab\cos C + 2ab + 2ab\cos C \Leftrightarrow 2c^2 \ge (a + b)^2 \quad (2).$$

Nếu tồn tại $D$ thỏa mãn đề bài thì tồn tại $x \in [0; c]$ sao cho:
$$CD^2 = AD \cdot DB = x(c - x) = x^2 + b^2 - 2bx\cos A \Leftrightarrow 2x^2 - (2b\cos A + c)x + b^2 = 0 \quad (3).$$
Phương trình (3) có nghiệm (khi đó hiển nhiên dương và $x \le c$) khi và chỉ khi:
$$\Delta = (2b\cos A + c)^2 - 8b^2 \ge 0 \Leftrightarrow 2b\cos A + c \ge 2\sqrt{2}b \Leftrightarrow c \ge 2b(\sqrt{2} - \cos A) \quad (5).$$
Thay $\cos A = \dfrac{c^2 + b^2 - a^2}{2bc}$ vào (5) ta được $c^2 \ge 2bc\sqrt{2} - c^2 - b^2 + a^2 \Leftrightarrow (c\sqrt{2} - b)^2 \ge a^2$ (6), tương đương (2), tức tương đương (1).

**Cách 2.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-11-2.svg' | relative_url }}" alt="Bài toán 94 — Cách 2">
</figure>

Vẽ đường tròn $(O)$ ngoại tiếp tam giác $ABC$. Gọi $D$ là điểm bất kỳ trên đoạn $AB$, $CD$ cắt $(O)$ ở $E$. Ta có $CD \cdot DE = AD \cdot DB$, nên $CD$ là trung bình nhân của $AD$ và $DB$ khi và chỉ khi $CD = DE$ (*). Tồn tại điểm $E$ thỏa mãn (*) khi và chỉ khi $CF \le HG$, trong đó $CF$ là đường cao hạ từ $C$ của $\triangle ABC$ và $HG$ là đường cao của hình viên phân $AHB$ tạo bởi dây $AB$ và cung không chứa $C$.

Gọi $R$ là bán kính của $(O)$, ta có $CF = 2R\sin A\sin B$ và $HG = R - R\cos C = 2R\sin^2\dfrac{C}{2}$. Do đó $CF \le HG \Leftrightarrow \sin A\sin B \le \sin^2\dfrac{C}{2}$.

*Nhận xét (Như Hoàng):* Rất tiếc là Tòa soạn không nhận được lời giải nào cho bài toán này.

## BÀI TẬP ĐỀ NGHỊ

*(Bạn đọc hãy gửi lời giải về Tòa soạn trước ngày 30/9/2024)*

**BÀI TOÁN 96.** *Tìm các cặp số nguyên $(a; b)$ sao cho đa thức $ax^{17} + bx^{16} + 1$ chia hết cho đa thức $x^2 - x - 1$.*

*— Khánh Hữu (Hà Nội)*
