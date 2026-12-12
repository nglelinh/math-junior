---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 562 – Kết quả đã đúng chưa?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Thanh Giang"
issue: 566
month: 8
year: 2024
magazine_pages: "47, 43"
pages: "47, 43"
lang: vi
permalink: /thtt/566/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## GIẢI ĐÁP: BÀI TOÁN XÁC SUẤT

*(Đề đăng trên TH&TT số 562, tháng 4 năm 2024)*

**Phân tích sai lầm.** Lời giải của bạn Minh sai ở chỗ không phải chọn $6$ học sinh nam trong $14$ học sinh nam hay $6$ học sinh nữ trong $16$ học sinh nữ mà các học sinh nam và nữ ở tổ 1 và tổ 2 là khác nhau, đồng thời cả hai bạn Minh và Xuân đều sai ở chỗ $n(\Omega) = C_{30}^6$. Ta lưu ý rằng không phải chọn ngẫu nhiên $6$ học sinh trong $30$ học sinh mà là chọn ngẫu nhiên $3$ học sinh ở tổ 1 và $3$ học sinh ở tổ 2.

**Lời giải đúng.** Tổ 1 có $8 + 7 = 15$ học sinh; tổ 2 có $6 + 9 = 15$ học sinh. Do đó:
$$n(\Omega) = C_{15}^3 \cdot C_{15}^3.$$
Gọi $A$ là biến cố cần tính xác suất; $A_1$: "số học sinh chọn được toàn nam"; $A_2$: "số học sinh chọn được toàn nữ".

Do việc chọn $3$ học sinh nam trong $8$ học sinh nam tổ 1 và $3$ học sinh nam trong $6$ học sinh nam tổ 2 nên $n(A_1) = C_8^3 \cdot C_6^3$. Tương tự $n(A_2) = C_7^3 \cdot C_9^3$. Do đó:
$$P(A) = \frac{n(A_1) + n(A_2)}{n(\Omega)} = \frac{C_8^3 \cdot C_6^3 + C_7^3 \cdot C_9^3}{C_{15}^3 \cdot C_{15}^3} = \frac{1120 + 2940}{207025} = \frac{116}{5915}.$$

*Nhận xét (Kihivi):* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.

## KẾT QUẢ ĐÃ ĐÚNG CHƯA?

**Bài toán.** *Trên mặt phẳng tọa độ $Oxy$ cho hai điểm $A(6; 0)$ và $B(0; -3)$ và đường thẳng $(d)$ có phương trình $y = -(m + 2)x + 2m + 2$ ($m$ là tham số, $m \neq -2; m \neq -\dfrac{5}{2}$). Tìm các giá trị của $m$ để $(d)$ chia tam giác $OAB$ ($O$ là gốc tọa độ) thành hai phần có diện tích bằng nhau.*

**Một học sinh giải như sau:**
Phương trình đường thẳng $AB$ là $y = \dfrac{1}{2}x - 3$. Hoành độ giao điểm $M$ của $(d)$ và $(AB)$ thỏa mãn:
$$-(m + 2)x + 2m + 2 = \frac{1}{2}x - 3 \Leftrightarrow (2m + 5)(x - 2) = 0 \Leftrightarrow x = 2 \Rightarrow M(2; -2).$$
Diện tích tam giác $OAB$ bằng $\dfrac{1}{2}OA \cdot OB = \dfrac{1}{2} \cdot 6 \cdot 3 = 9$. Đường thẳng $(d)$ cắt $Oy$ tại điểm $C$ có tung độ $2m + 2$, cắt $Ox$ tại điểm $D$ có hoành độ $\dfrac{2m + 2}{m + 2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-12-1.svg' | relative_url }}" alt="Hình 1 — Trường hợp (d) cắt đoạn OB tại C">
  <figcaption>Hình 1</figcaption>
</figure>

- **TH1:** $(d)$ cắt đoạn $OB$ tại $C$ (h.1). Khi đó:
$$S_{\triangle MBC} = \frac{1}{2}S_{\triangle OAB} \Leftrightarrow \frac{1}{2}d(M, Oy) \cdot BC = \frac{9}{2} \Leftrightarrow 2 \cdot (2m + 2 + 3) = 9 \Leftrightarrow 4m + 10 = 9 \Leftrightarrow m = -\frac{1}{4}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-12-2.svg' | relative_url }}" alt="Hình 2 — Trường hợp (d) cắt đoạn OA tại D">
  <figcaption>Hình 2</figcaption>
</figure>

- **TH2:** $(d)$ cắt đoạn $OA$ tại $D$ (h.2). Khi đó:
$$S_{\triangle MAD} = \frac{1}{2}S_{\triangle OAB} \Leftrightarrow \frac{1}{2}d(M, Ox) \cdot AD = \frac{9}{2} \Leftrightarrow 2 \cdot \left(6 - \frac{2m + 2}{m + 2}\right) = 9 \Leftrightarrow 8m + 20 = 9m + 18 \Leftrightarrow m = 2.$$

Vậy $m = 2$; $m = -\dfrac{1}{4}$.

*Theo bạn kết quả trên đã đúng chưa?*
*— Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên)*

---

*Đính chính (TH&TT):* Trong danh sách các bạn được khen ở chuyên mục "Sai lầm ở đâu", trên TH&TT số 565, tháng 7.2024 đã viết: Huỳnh Trịnh Vĩnh Phú, xin được sửa là: **Huỳnh Trịnh Vĩnh Phúc**. Thành thật xin lỗi em Phúc và bạn đọc.
