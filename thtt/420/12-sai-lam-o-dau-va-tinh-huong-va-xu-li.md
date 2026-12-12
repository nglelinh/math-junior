---
layout: thtt_article
title: "Giải đáp bài «Một cách tính tổng» & Tình huống và xử lí"
slug: "12-sai-lam-o-dau-va-tinh-huong-va-xu-li"
section: "Sai lầm ở đâu? & Tình huống và xử lí"
author: "Ngọc Hiền, Cao Ngọc Toản"
issue: 420
month: "06"
year: 2012
magazine_pages: "28"
pages: "28"
lang: vi
permalink: /thtt/420/12-sai-lam-o-dau-va-tinh-huong-va-xu-li/
---

## Sai lầm ở đâu? — Giải đáp bài «Một cách tính tổng»

*(Đề đăng trên THTT số 415, tháng 1 năm 2012)*

Các bạn gửi bài toán đến Tòa soạn đều chỉ đúng chỗ sai trong lời giải bài toán. Nguyên nhân là hằng đẳng thức

$$(a - b)^4 = a^4 + b^4 + 6a^2 b^2 - 4ab(a^2 + b^2)$$

không thể áp dụng được cho các vectơ. Từ đó ta thấy $MA^4 + MB^4 + MC^4 = 24R^4$ là kết quả không đúng! Sau đây là một cách giải đúng cho bài toán này:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/420/figures/12-mot-cach-tinh-tong.svg' | relative_url }}" alt="Hình vẽ giải đáp bài Một cách tính tổng">
  <figcaption>Tam giác đều $ABC$ nội tiếp $(O)$ với $M$ thuộc cung nhỏ $AB$</figcaption>
</figure>

- Nếu $M$ trùng với một trong ba đỉnh $A, B, C$ thì $MA^4 + MB^4 + MC^4 = 2a^4$ ($a$ là cạnh của tam giác đều $ABC$), hay $MA^4 + MB^4 + MC^4 = 18R^4$.
- Giả sử $M$ thuộc cung $\widehat{AB}$ (không chứa $C$). Áp dụng định lí Ptolemy cho tứ giác nội tiếp $MACB$, ta có $MA \cdot BC + MB \cdot AC = MC \cdot AB \Rightarrow MA + MB = MC$. Kẻ $BH \perp AM$ ($H \in AM$).

Do $\widehat{BMH} = \widehat{ACB} = 60^\circ$, nên $MH = \dfrac{MB}{2}$, $BH = \dfrac{MB\sqrt{3}}{2}$. Từ định lí Pythagore cho tam giác vuông $AHB$ ta thấy

$$a^2 = AB^2 = AH^2 + BH^2 = \left(MA + \frac{MB}{2}\right)^2 + \frac{3MB^2}{4} = MA^2 + MB^2 + MA \cdot MB.$$

Từ đó

$$MA^4 + MB^4 + MC^4 = MA^4 + MB^4 + (MA + MB)^4$$

$$= 2(MA^4 + MB^4 + 2MA^3 \cdot MB + 3MA^2 \cdot MB^2 + 2MA \cdot MB^3)$$

$$= 2(MA^2 + MB^2 + MA \cdot MB)^2 = 2a^4, \text{ hay } MA^4 + MB^4 + MC^4 = 18R^4.$$

**Nhận xét.** Có 5 bạn có lời bình tốt hơn cả và gửi bài sớm về Tòa soạn đến từ Thái Bình, Nghệ An, Bà Rịa – Vũng Tàu và TP. Hồ Chí Minh.

*NGỌC HIỀN*

---

## Tình huống và xử lí

Trong tiết ôn tập, thầy giáo cho cả lớp luyện tập bằng một bài toán:

*Tìm $m$ để đồ thị hàm số $y = x^3 + mx + 2$ cắt trục hoành chỉ tại một điểm.*

Sau khi tổ chức hoạt động nhóm tìm lời giải. Có ba trong bốn nhóm đồng tình với hướng giải dưới đây:

**Lời giải.** Ta có $y' = 3x^2 + m$, $\forall x \in \mathbb{R}$.

Đồ thị hàm số $y = x^3 + mx + 2$ cắt trục hoành chỉ tại một điểm khi và chỉ khi phương trình $y' = 3x^2 + m = 0$ có một nghiệm kép hoặc vô nghiệm, điều này tương đương với

$$-\frac{m}{3} \le 0 \Leftrightarrow m \ge 0.$$

Một lời giải ngắn gọn! Tuy nhiên nhóm còn lại vẫn chưa bằng lòng, mặc dù không đưa ra được lời giải khác. Trong tình huống này, chúng ta xử lí như thế nào?

*CAO NGỌC TOẢN (GV THPT Tam Giang, Phong Điền, Thừa Thiên – Huế)*
