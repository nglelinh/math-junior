---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 70 & Đề bài toán 72"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-70"
section: "Nhiều cách giải cho một bài toán"
author: "Mai Văn Năm (Ninh Bình), Lê Mai (Hà Nội), Trịnh Văn Cảnh (Bình Dương)"
issue: 550
month: 4
year: 2023
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/550/11-nhieu-cach-giai-cho-mot-bai-toan-70/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

### Bài toán 70
*Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = 2022$. Chứng minh rằng:*
$$\frac{\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} }{\sqrt{ab} + \sqrt{bc} + \sqrt{ca} } \ge 2.$$

#### Lời giải

**Cách 1.** Sử dụng BĐT Cauchy, ta có:
$$b + c \ge 2\sqrt{bc} \Leftrightarrow a + b + c \ge a + 2\sqrt{bc} \Leftrightarrow a(a + b + c) \ge a^2 + 2a\sqrt{bc}$$
$$\Leftrightarrow a^2 + ab + ac + bc \ge a^2 + 2a\sqrt{bc} + bc \Leftrightarrow a^2 + 2022 \ge (a + \sqrt{bc})^2 \Leftrightarrow \sqrt{a^2 + 2022} \ge a + \sqrt{bc}.$$
Tương tự ta có $\sqrt{b^2 + 2022} \ge b + \sqrt{ca}$; $\sqrt{c^2 + 2022} \ge c + \sqrt{ab}$. Cộng các BĐT theo vế ta được:
$$\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} \ge a + b + c + \sqrt{ab} + \sqrt{bc} + \sqrt{ca}.$$
Mặt khác ta luôn có $a + b + c \ge \sqrt{ab} + \sqrt{bc} + \sqrt{ca}$, suy ra:
$$\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} \ge 2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca})$$
hay
$$\frac{\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} }{\sqrt{ab} + \sqrt{bc} + \sqrt{ca} } \ge 2 \quad \text{(đpcm)}.$$
Đẳng thức xảy ra khi $a = b = c = \sqrt{674}$.

**Cách 2.** Sử dụng BĐT Cauchy, ta có:
$$\sqrt{a^2 + 2022} = \sqrt{a}\cdot\sqrt{a + \frac{2022}{a} } = \sqrt{a}\cdot\sqrt{a + \frac{ab + bc + ca}{a} } = \sqrt{a}\cdot\sqrt{a + b + c + \frac{bc}{a} } \ge \sqrt{a}\cdot\sqrt{b + c + 2\sqrt{bc} }.$$
Suy ra $\sqrt{a^2 + 2022} \ge \sqrt{a}(\sqrt{b} + \sqrt{c})$. Tương tự $\sqrt{b^2 + 2022} \ge \sqrt{b}(\sqrt{c} + \sqrt{a})$ và $\sqrt{c^2 + 2022} \ge \sqrt{c}(\sqrt{a} + \sqrt{b})$. Cộng theo vế ta được:
$$\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} \ge 2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}),$$
suy ra đpcm.

**Cách 3.** Ta có $\sqrt{a^2 + 2022} = \sqrt{a^2 + ab + ac + bc} = \sqrt{(a + b)(a + c)}$. Tương tự $\sqrt{b^2 + 2022} = \sqrt{(b + c)(b + a)}$; $\sqrt{c^2 + 2022} = \sqrt{(c + a)(c + b)}$.

Theo BĐT Bunyakovsky ta có:
$$(a + \sqrt{bc})^2 = (\sqrt{a}\cdot\sqrt{a} + \sqrt{b}\cdot\sqrt{c})^2 \le (a + b)(a + c) \Leftrightarrow \sqrt{(a + b)(a + c)} \ge a + \sqrt{bc}.$$
Tương tự cho hai biểu thức còn lại, cộng theo vế và dùng $a + b + c \ge \sqrt{ab} + \sqrt{bc} + \sqrt{ca}$ ta có đpcm.

**Cách 4.** Áp dụng BĐT Minkovsky ta có:
$$\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} \ge \sqrt{(a + b + c)^2 + (\sqrt{2022} + \sqrt{2022} + \sqrt{2022})^2}.$$
Ta luôn có $(a + b + c)^2 \ge 3(ab + bc + ca) = 3 \cdot 2022$ và $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} \le \sqrt{3(ab + bc + ca)} = \sqrt{3 \cdot 2022}$. Do đó:
$$\frac{\sqrt{a^2 + 2022} + \sqrt{b^2 + 2022} + \sqrt{c^2 + 2022} }{\sqrt{ab} + \sqrt{bc} + \sqrt{ca} } \ge \frac{\sqrt{3 \cdot 2022 + 9 \cdot 2022} }{\sqrt{3 \cdot 2022} } = 2.$$

**Cách 5 (Phương pháp lượng giác).** Từ giả thiết $ab + bc + ca = 2022$ suy ra:
$$\frac{a}{\sqrt{2022} }\cdot\frac{b}{\sqrt{2022} } + \frac{b}{\sqrt{2022} }\cdot\frac{c}{\sqrt{2022} } + \frac{c}{\sqrt{2022} }\cdot\frac{a}{\sqrt{2022} } = 1.$$
Do đó tồn tại tam giác $ABC$ có các góc thỏa mãn $\tan\dfrac{A}{2} = \dfrac{a}{\sqrt{2022} }$; $\tan\dfrac{B}{2} = \dfrac{b}{\sqrt{2022} }$; $\tan\dfrac{C}{2} = \dfrac{c}{\sqrt{2022} }$. Bài toán đưa về chứng minh:
$$\frac{\sqrt{1 + \tan^2\frac{A}{2} } + \sqrt{1 + \tan^2\frac{B}{2} } + \sqrt{1 + \tan^2\frac{C}{2} } }{\sqrt{\tan\frac{A}{2}\tan\frac{B}{2} } + \sqrt{\tan\frac{B}{2}\tan\frac{C}{2} } + \sqrt{\tan\frac{C}{2}\tan\frac{A}{2} } } \ge 2 \quad (*).$$
Thật vậy, $(*)$ tương đương với:
$$\frac{1}{\cos\frac{A}{2} } + \frac{1}{\cos\frac{B}{2} } + \frac{1}{\cos\frac{C}{2} } \ge 2\!\left(\sqrt{\tan\frac{A}{2}\tan\frac{B}{2} } + \sqrt{\tan\frac{B}{2}\tan\frac{C}{2} } + \sqrt{\tan\frac{C}{2}\tan\frac{A}{2} }\right).$$
Sử dụng kết quả quen thuộc $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2} \le \dfrac{3\sqrt{3} }{2}$, ta có:
$$\text{VT} = \frac{1}{\cos\frac{A}{2} } + \frac{1}{\cos\frac{B}{2} } + \frac{1}{\cos\frac{C}{2} } \ge \frac{9}{\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} } \ge \frac{9}{\frac{3\sqrt{3} }{2} } = 2\sqrt{3}.$$
Và
$$\text{VP} \le 2\sqrt{3\!\left(\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2}\right)} = 2\sqrt{3}.$$
Vậy $\text{VT} \ge \text{VP}$.
*— Mai Văn Năm (GV THCS Khánh Hồng, Yên Khánh, Ninh Bình)*

*Nhận xét.* Các bạn *Dương Gia Huân* (TP. Hồ Chí Minh), *Hà Phương Anh* (Phú Thọ), *Nguyễn Hùng Cường* (Bình Định) và thầy *Nguyễn Văn Cảnh* (Long An — có thêm cách dùng BĐT Jensen cho hàm lồi $f(x) = \sqrt{x^2 + 2022}$ kết hợp Bunyakovsky) đã đóng góp nhiều cách giải hay.
*— Lê Mai (Hà Nội)*

---

### Bài toán 72 (Đề ra)
*Mời các bạn gửi lời giải Bài toán 72 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 31.5.2023.*

**Bài toán 72.** Cho tam giác $ABC$. Gọi $D$ là trung điểm của $AB$, $E$ là điểm thuộc cạnh $AC$ sao cho $EA = 2EC$. Gọi $F$ là giao điểm của $DE$ và $BC$. Chứng minh rằng $CF = CB$.
*— Trịnh Văn Cảnh (GV THCS và THPT Nguyễn Khuyến, TP. Thủ Dầu Một, Bình Dương)*
