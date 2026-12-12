---
layout: thtt_article
title: "Định lí sin dạng đại số"
slug: 07-dinh-li-sin-dang-dai-so
section: "Bạn đọc trao đổi"
author: "Nguyễn Minh Hà (trả lời bạn Phạm Nam Khánh, 10T, THPT chuyên Hà Nội - Amsterdam)"
issue: 465
month: "03"
year: 2016
magazine_pages: "15, tiếp 27"
pages: [17, 29]
lang: vi
permalink: /thtt/465/07-dinh-li-sin-dang-dai-so/
---

Bạn *Phạm Nam Khánh*, 10T, THPT chuyên Hà Nội - Amsterdam có gửi tới Tòa soạn Tạp chí TH&TT bức thư sau:

> *Kính gửi các thầy cô trong Ban biên tập Tạp chí TH&TT, năm nay em học lớp 10, bước đầu làm quen với khái niệm độ dài đại số và khái niệm góc định hướng, sau những bỡ ngỡ ban đầu, em cũng hiểu ra rằng khái niệm độ dài đại số và khái niệm góc định hướng là những công cụ quan trọng giúp ta đại số hóa hình học về phương diện độ dài đoạn thẳng và số đo góc. Tuy nhiên sử dụng thành thạo khái niệm độ dài đại số và khái niệm góc định hướng lại là vấn đề không đơn giản. Có rất nhiều bài toán em biết chắc chắn rằng để giải chúng cần phải sử dụng khái niệm độ dài đại số và khái niệm góc định hướng nhưng em vẫn không giải được. Kính mong các thầy cô trong Ban biên tập giúp em giải một bài toán như vậy.*

### Bài toán
Cho tam giác $ABC$ và điểm $M$ không thuộc các đường thẳng $BC, CA, AB$. $A_1, B_1, C_1$ theo thứ tự là giao điểm của $AM, BM, CM$ và $BC, CA, AB$. $A_2, B_2, C_2$ theo thứ tự là giao điểm thứ hai của đường tròn ngoại tiếp các tam giác $AB_1C_1, BC_1A_1, CA_1B_1$ và đường tròn ngoại tiếp tam giác $ABC$. $A_3, B_3, C_3$ theo thứ tự là giao điểm của $BC, CA, AB$ với $AA_2, BB_2, CC_2$. Chứng minh rằng $A_3, B_3, C_3$ thẳng hàng.

---

*Nhận thấy đề nghị của bạn Phạm Nam Khánh cũng là đề nghị của rất nhiều bạn khác, Tòa soạn Tạp chí TH&TT giới thiệu với các bạn lời giải bài toán trên của TS Nguyễn Minh Hà.*

Ta cần có hai bổ đề.

**Bổ đề 1.** Cho tam giác $ABC$, $\vec{\alpha}, \vec{\beta}, \vec{\gamma}$ theo thứ tự là vectơ định hướng của các đường thẳng $BC, CA, AB$. Khi đó

$$\frac{\sin(\vec{\beta}, \vec{\gamma})}{\overline{BC}} = \frac{\sin(\vec{\gamma}, \vec{\alpha})}{\overline{CA}} = \frac{\sin(\vec{\alpha}, \vec{\beta})}{\overline{AB}}.$$

Bổ đề 1 được gọi là định lí sin dạng đại số, có thể tìm thấy phép chứng minh nó trong cuốn sách *Hình học phẳng định hướng*, tr. 137, 138.

**Bổ đề 2.** Cho tam giác $ABC$. Các điểm $E, F$ theo thứ tự thuộc các đường thẳng $AB, AC$ (khác $A, B, C$). $D$ là giao điểm thứ hai của đường tròn ngoại tiếp các tam giác $ABC, AEF$. Gọi $M$ là giao điểm của $AD$ và $BC$. Khi đó

$$\frac{\overline{MB}}{\overline{MC}} = \frac{\overline{AB} \cdot \overline{EB}}{\overline{AC} \cdot \overline{FC}}.$$

**Chứng minh.** (h.1)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/dinh-li-sin-h1.svg' | relative_url }}" alt="Hình 1 — Chứng minh Bổ đề 2">
  <figcaption>Hình 1</figcaption>
</figure>

Định hướng các đường thẳng $BC, CA, AB, DM, DB, DC, DE, DF$ bởi các vectơ $\vec{\alpha}, \vec{\beta}, \vec{\gamma}, \vec{m}, \vec{b}, \vec{c}, \vec{e}, \vec{f}$.

Dễ thấy

$$(BE, BD) \equiv (BA, BD) \equiv (CA, CD) \equiv (CF, CD) \pmod{\pi};$$

$$(EB, ED) \equiv (EA, ED) \equiv (FA, FD) \equiv (FC, FD) \pmod{\pi}.$$

Do đó các tam giác $DBE, DCF$ đồng dạng cùng hướng. Vậy không mất tính tổng quát giả sử

$$(\vec{\gamma}, \vec{b}) \equiv (\vec{\beta}, \vec{c}) \pmod{2\pi};\quad (\vec{\gamma}, \vec{e}) \equiv (\vec{\beta}, \vec{f}) \pmod{2\pi};\quad (\vec{b}, \vec{e}) \equiv (\vec{c}, \vec{f}) \pmod{2\pi}.$$

Từ đó, áp dụng bổ đề 1 cho các tam giác $AMB, AMC, ABC, ABD, ACD, DBE, DCF$, suy ra

$$\begin{aligned}
\frac{\overline{MB}}{\overline{MC}} &= \frac{\overline{MB}}{\overline{MA}} \cdot \frac{\overline{MA}}{\overline{MC}} = \frac{\sin(\vec{\gamma}, \vec{m})}{\sin(\vec{\gamma}, \vec{\alpha})} \cdot \frac{\sin(\vec{\beta}, \vec{\alpha})}{\sin(\vec{\beta}, \vec{m})} \\
&= \frac{\sin(\vec{\beta}, \vec{\alpha})}{\sin(\vec{\gamma}, \vec{\alpha})} \cdot \frac{\sin(\vec{\gamma}, \vec{m})}{\sin(\vec{\beta}, \vec{m})} = \frac{\sin(\vec{\beta}, \vec{\alpha})}{\sin(\vec{\gamma}, \vec{\alpha})} \cdot \frac{\sin(\vec{\gamma}, \vec{m})}{\sin(\vec{\gamma}, \vec{b})} \cdot \frac{\sin(\vec{\beta}, \vec{c})}{\sin(\vec{\beta}, \vec{m})} \\
&= \frac{\overline{BA}}{\overline{CA}} \cdot \frac{\overline{DB}}{\overline{DA}} \cdot \frac{\overline{DA}}{\overline{DC}} = \frac{\overline{BA}}{\overline{CA}} \cdot \frac{\overline{DB}}{\overline{DC}} = \frac{\overline{BA}}{\overline{CA}} \cdot \frac{\overline{EB}}{\overline{FC}} \cdot \frac{\overline{DB}}{\overline{EB}} \cdot \frac{\overline{FC}}{\overline{DC}} \\
&= \frac{\overline{AB}}{\overline{AC}} \cdot \frac{\overline{EB}}{\overline{FC}} \cdot \frac{\sin(\vec{\gamma}, \vec{e})}{\sin(\vec{b}, \vec{e})} \cdot \frac{\sin(\vec{c}, \vec{f})}{\sin(\vec{\beta}, \vec{f})} = \frac{\overline{AB} \cdot \overline{EB}}{\overline{AC} \cdot \overline{FC}}.
\end{aligned}$$

---

**Trở lại bài toán trên** (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/dinh-li-sin-h2.svg' | relative_url }}" alt="Hình 2 — Áp dụng Bổ đề 2 cho bài toán">
  <figcaption>Hình 2</figcaption>
</figure>

Theo bổ đề 2, chú ý rằng $AA_1, BB_1, CC_1$ đồng quy tại $M$, theo định lí Ceva, ta có

$$\frac{\overline{A_3 B}}{\overline{A_3 C}} \cdot \frac{\overline{B_3 C}}{\overline{B_3 A}} \cdot \frac{\overline{C_3 A}}{\overline{C_3 B}} = \frac{\overline{AB} \cdot \overline{C_1 B}}{\overline{AC} \cdot \overline{B_1 C}} \cdot \frac{\overline{BC} \cdot \overline{A_1 C}}{\overline{BA} \cdot \overline{C_1 A}} \cdot \frac{\overline{CA} \cdot \overline{B_1 A}}{\overline{CB} \cdot \overline{A_1 B}} = \frac{\overline{AB}}{\overline{BA}} \cdot \frac{\overline{BC}}{\overline{CB}} \cdot \frac{\overline{CA}}{\overline{AC}} \cdot \frac{\overline{A_1 C}}{\overline{A_1 B}} \cdot \frac{\overline{B_1 A}}{\overline{B_1 C}} \cdot \frac{\overline{C_1 B}}{\overline{C_1 A}} = (-1) \cdot (-1) \cdot (-1) \cdot (-1) = 1.$$

Theo định lí Menelaus, $A_3, B_3, C_3$ thẳng hàng. $\square$

---

*Đọc lại cho đúng (trang 27):* Trong TH&TT số 463:
- Biểu thức trong đề bài T11/463 (trang 17) bị in sót, xin sửa đúng là: $\dfrac{m^{2^n - 1} - 1}{m - 1} - m^n$.
- Có một sai sót trong hệ điều kiện của đề bài thí dụ 8 (trang 31), xin được sửa đúng là: $\begin{cases} x + 2y + z \le 25 \\ 3x + z \le 33. \end{cases}$
