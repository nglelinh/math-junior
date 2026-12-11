---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải Bài toán 74 & Đề Bài toán 76"
slug: "12-du-lich-the-gioi-qua-cac-bai-toan-hay-74"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 545
month: 11
year: 2022
magazine_pages: "46"
lang: vi
permalink: /thtt/545/12-du-lich-the-gioi-qua-cac-bai-toan-hay-74/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/photos/sec-du-lich.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 74

**BÀI TOÁN 74 *(Dự tuyển IMO 1991)*.** *Cho tam giác $ABC$, $I$ là tâm đường tròn nội tiếp tam giác. Các đường phân giác trong các góc $A, B, C$ lần lượt cắt các cạnh đối diện tại $A', B', C'$. Chứng minh rằng:*
$$\frac{1}{4} < \frac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} \le \frac{8}{27}.$$

**Lời giải.** *(Của bạn Nguyễn Hùng Cường, Xã Nhơn Mỹ, TX. An Nhơn, Bình Định)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/545/figures/fig-12-bt74.svg' | relative_url }}" alt="Hình vẽ Bài toán 74 — Dự tuyển IMO 1991">
</figure>

Trước hết ta chứng minh: $\dfrac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} \le \dfrac{8}{27}$.

Gọi độ dài ba cạnh của tam giác là $BC = a, CA = b, AB = c$. Theo tính chất đường phân giác trong tam giác $ABC$ ta có:
$$\frac{BA'}{CA'} = \frac{AB}{AC} = \frac{c}{b} \Leftrightarrow \frac{BA'}{CA' + BA'} = \frac{c}{b + c} \Leftrightarrow \frac{BA'}{BC} = \frac{c}{b + c} \Rightarrow BA' = \frac{ac}{b + c}.$$

Theo tính chất đường phân giác trong tam giác $ABA'$ ta có:
$$\frac{IA'}{IA} = \frac{BA'}{BA} = \frac{ac}{c(b + c)} = \frac{a}{b + c}.$$

Do đó:
$$\frac{IA}{AA'} = \frac{IA}{IA + IA'} = \frac{1}{1 + \dfrac{IA'}{IA}} = \frac{1}{1 + \dfrac{a}{b + c}} = \frac{b + c}{a + b + c}.$$

Tương tự: $\dfrac{IB}{BB'} = \dfrac{a + c}{a + b + c}$; $\dfrac{IC}{CC'} = \dfrac{a + b}{a + b + c}$.

Suy ra:
$$\frac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} = \frac{(a + b)(b + c)(c + a)}{(a + b + c)^3} \quad (1).$$

Theo BĐT Cauchy ta có:
$$(a + b)(b + c)(c + a) \le \left(\frac{a + b + b + c + c + a}{3}\right)^3 = \frac{8(a + b + c)^3}{27} \quad (2).$$

Từ $(1)$ và $(2)$ suy ra: $\dfrac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} \le \dfrac{8}{27}$. Đẳng thức xảy ra $\Leftrightarrow a = b = c \Leftrightarrow \triangle ABC$ đều.

Bây giờ ta chứng minh $\dfrac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} > \dfrac{1}{4}$.

Ta có: $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)$.

Mà:
$$\begin{aligned}
(a + b)(b + c)(c + a) &> a^2(b + c) + b^2(c + a) + c^2(a + b) \\
&= a^2(b + c - a) + b^2(c + a - b) + c^2(a + b - c) + a^3 + b^3 + c^3 \\
&> a^3 + b^3 + c^3
\end{aligned}$$
nên $(a + b + c)^3 = a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a) < 4(a + b)(b + c)(c + a)$ hay:
$$\frac{(a + b)(b + c)(c + a)}{(a + b + c)^3} > \frac{1}{4} \quad (3).$$

Từ $(1)$ và $(3)$ suy ra: $\dfrac{AI \cdot BI \cdot CI}{AA' \cdot BB' \cdot CC'} > \dfrac{1}{4}$.

*Nhận xét.* Ngoài bạn *Cường*, các bạn: *Trần Cẩm Tú*, 9B, THCS Trần Phú, H. Nông Cống, **Thanh Hóa**; *Nguyễn Chánh Thiện*, 8/14, THCS Lê Quý Đôn, Q. 3, **TP. Hồ Chí Minh**; *Đào Văn Nam*, THPT Phương Nam, Định Công, Q. Hoàng Mai, **Hà Nội**, cũng có lời giải đúng. Xin hoan nghênh các bạn.

*— Như Hoàng*

---

## Bài tập đề nghị

*Sau đây là bài tập đề nghị. Bạn đọc hãy gửi lời giải về Tòa soạn TH&TT trước ngày 31.12.2022.*

**BÀI TOÁN 76.** *Tìm số nguyên dương lớn nhất $N$ sao cho số tất cả các số trong tập hợp $\{1, 2, 3, \dots, N\}$ chia hết cho $3$ bằng số tất cả các số chia hết cho $5$ hoặc $7$ hoặc cả hai.*

*— Khánh Hữu (Hà Nội)*
