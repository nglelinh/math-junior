---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 546 & Kết quả đúng hay sai?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi, Nguyễn Thanh Giang (Hưng Yên)"
issue: 550
month: 4
year: 2023
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/550/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/550/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Lời giải có đúng không?
*(Đề đăng trên TH&TT số 546, tháng 12 năm 2022)*

**Phân tích sai lầm.** Lời giải trên là không đúng ở bước:

*"Và theo cách đặt thì $a = \sqrt{(x - 1)^2 + 1} \Leftrightarrow a^2 - 1 = (x - 1)^2$, cho nên ta được $x - 1 = \sqrt{a^2 - 1}$."*

Lẽ ra từ $a^2 - 1 = (x - 1)^2 \Leftrightarrow \left[\begin{array}{l} x - 1 = \sqrt{a^2 - 1} \\ x - 1 = -\sqrt{a^2 - 1}. \end{array}\right.$

**Lời giải đúng.** Ta biến đổi PT đã cho như sau:
$$5x^2 - 10x = 4(x - 1)\sqrt{x^2 - 2x + 2} \Leftrightarrow 4(x^2 - 2x + 2) - 4(x - 1)\sqrt{x^2 - 2x + 2} + (x - 1)^2 = 9.$$
Do đó ta được $\left(2\sqrt{x^2 - 2x + 2} - (x - 1)\right)^2 = 9$. Suy ra:
$$\left[\begin{array}{l} 2\sqrt{x^2 - 2x + 2} - (x - 1) = 3 \\ 2\sqrt{x^2 - 2x + 2} - (x - 1) = -3. \end{array}\right.$$

- **TH1:** $2\sqrt{x^2 - 2x + 2} - (x - 1) = 3 \Leftrightarrow 2\sqrt{x^2 - 2x + 2} = x + 2 \Leftrightarrow \begin{cases} x \ge -2 \\ 4(x^2 - 2x + 2) = (x + 2)^2. \end{cases}$
Khi đó $4(x^2 - 2x + 2) = (x + 2)^2 \Leftrightarrow 3x^2 - 12x + 4 = 0 \Leftrightarrow x = \dfrac{6 \pm 2\sqrt{6} }{3}$. So với điều kiện ta nhận cả hai nghiệm trên.

- **TH2:** $2\sqrt{x^2 - 2x + 2} - (x - 1) = -3 \Leftrightarrow 2\sqrt{x^2 - 2x + 2} = x - 4 \Leftrightarrow \begin{cases} x \ge 4 \\ 4(x^2 - 2x + 2) = (x - 4)^2. \end{cases}$
Ta có $4(x^2 - 2x + 2) = (x - 4)^2 \Leftrightarrow 3x^2 - 8 = 0$. Phương trình trên có các nghiệm đều nhỏ hơn $4$ nên ta không nhận các nghiệm này.

**Kết luận:** Phương trình có nghiệm $x = \dfrac{6 \pm 2\sqrt{6} }{3}$.

*Nhận xét.* Bạn *Nguyễn Hùng Cường* (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng. Xin hoan nghênh bạn.
*— Kihivi*

---

### Kết quả đúng hay sai?

**Bài toán.** Đội thanh niên tình nguyện của một trường THPT gồm $15$ học sinh, trong đó có $2$ học sinh khối 12, $7$ học sinh khối 11 và $6$ học sinh khối 10. Chọn ngẫu nhiên $6$ học sinh tham gia một hoạt động tình nguyện. Tính xác suất để chọn được $6$ học sinh có đủ học sinh cả ba khối.

**Một học sinh có lời giải như sau:**

Số cách chọn $6$ học sinh từ $15$ học sinh là $C_{15}^6 = 5005$. Số phần tử không gian mẫu là $n(\Omega) = 5005$.

Gọi $A$ là biến cố *"Chọn được $6$ học sinh có đủ cả ba khối"*. Khi đó $\overline{A}$ là biến cố *"Chọn được $6$ học sinh không đủ ba khối"*.

Xét số cách chọn của biến cố $\overline{A}$:
- **TH1:** $6$ học sinh thuộc cùng một khối. $6$ học sinh cùng thuộc khối 10: có $C_6^6 = 1$ (cách chọn); $6$ học sinh cùng thuộc khối 11: có $C_7^6 = 7$ (cách chọn). Trường hợp này có $8$ cách chọn.
- **TH2:** $6$ học sinh thuộc hai khối. Số cách chọn được $6$ học sinh thuộc khối 12 và khối 11 là $C_9^6$; số cách chọn được $6$ học sinh thuộc khối 12 và khối 10 là $C_8^6$; số cách chọn được $6$ học sinh thuộc khối 11 và khối 10 là $C_{13}^6$.

Khi đó số phần tử của $\overline{A}$ là $n(\overline{A}) = 8 + C_9^6 + C_8^6 + C_{13}^6 = 1836$.

Do đó $P(\overline{A}) = \dfrac{1836}{5005}$. Vậy xác suất cần tìm là:
$$P(A) = 1 - P(\overline{A}) = 1 - \frac{1836}{5005} = \frac{3169}{5005}.$$

**Theo bạn kết quả trên đúng hay sai?**
*— Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*
