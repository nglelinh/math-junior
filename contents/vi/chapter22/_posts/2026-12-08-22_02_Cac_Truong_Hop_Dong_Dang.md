---
layout: post
title: "Các trường hợp đồng dạng của hai tam giác"
chapter: '22'
order: 2
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Ba trường hợp đồng dạng của hai tam giác (c.c.c, c.g.c, g.g) và tính chất tỉ số đường cao, tỉ số diện tích."
---

Để chứng minh hai tam giác đồng dạng, ta không cần kiểm tra đủ cả $3$ góc và $3$ tỉ số cạnh. Giống như ba trường hợp bằng nhau, ta chỉ cần một trong ba dấu hiệu gọn hơn nhiều: **c.c.c**, **c.g.c** hoặc chỉ cần **2 cặp góc bằng nhau (g.g)**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và vận dụng thành thạo $3$ trường hợp đồng dạng: **c.c.c**, **c.g.c** và **g.g**;
- chứng minh các đẳng thức tích độ dài (như $AB \cdot CD = EF \cdot GH$) bằng cách lập tỷ lệ từ hai tam giác đồng dạng;
- tính tỉ số đường cao và **tỉ số diện tích** ($k^2$) của hai tam giác đồng dạng.

</div>

## Ba trường hợp đồng dạng

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Ba trường hợp đồng dạng của tam giác).** Hai tam giác $\triangle A'B'C'$ và $\triangle ABC$ đồng dạng nếu thoả mãn một trong ba điều kiện sau:
1. **Cạnh – cạnh – cạnh (c.c.c):** $\dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{C'A'}{CA}$.
2. **Cạnh – góc – cạnh (c.g.c):** $\dfrac{A'B'}{AB} = \dfrac{A'C'}{AC}$ và $\widehat{A'} = \widehat{A}$ (góc xen giữa bằng nhau).
3. **Góc – góc (g.g):** $\widehat{A'} = \widehat{A}$ và $\widehat{B'} = \widehat{B}$ (hai góc bằng nhau!).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tỉ số đường cao và diện tích).** Nếu $\triangle A'B'C' \backsim \triangle ABC$ theo tỉ số đồng dạng $k$ thì:
- Tỉ số hai đường cao tương ứng bằng **$k$**.
- Tỉ số hai diện tích bằng **$k^2$**: $\dfrac{S_{\triangle A'B'C'}}{S_{\triangle ABC}} = k^2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $\triangle ABC$ nhọn có hai đường cao $BD$ và $CE$ cắt nhau tại $H$. Chứng minh $AE \cdot AB = AD \cdot AC$.

**Lời giải.** Xét $\triangle ABD$ và $\triangle ACE$ có:
- $\widehat{ADB} = \widehat{AEC} = 90^\circ$ (vì $BD \perp AC, CE \perp AB$),
- $\widehat{A}$ là góc chung.

Suy ra $\triangle ABD \backsim \triangle ACE$ (g.g). Do đó $\dfrac{AB}{AC} = \dfrac{AD}{AE} \implies AE \cdot AB = AD \cdot AC$.
</div>

## Bài tập

**Bài tập 1 (Nhận biết).** Cho hai tam giác có độ dài các cạnh lần lượt là $(3\text{ cm}; 4\text{ cm}; 5\text{ cm})$ và $(6\text{ cm}; 8\text{ cm}; 10\text{ cm})$. Hai tam giác này có đồng dạng không? Tỉ số đồng dạng là bao nhiêu?

<details>
<summary>Đáp án</summary>

Có, vì $\dfrac{6}{3} = \dfrac{8}{4} = \dfrac{10}{5} = 2$. Hai tam giác đồng dạng theo trường hợp c.c.c với tỉ số đồng dạng $k = 2$ (hoặc $\dfrac{1}{2}$).

</details>

**Bài tập 2 (Thông hiểu).** Hai tam giác đồng dạng có tỉ số đồng dạng là $k = \dfrac{2}{3}$. Nếu diện tích tam giác lớn là $45\text{ cm}^2$, tính diện tích tam giác nhỏ.

<details>
<summary>Đáp án</summary>

Tỉ số diện tích là $k^2 = \left(\dfrac{2}{3}\right)^2 = \dfrac{4}{9}$.
Diện tích tam giác nhỏ: $45 \cdot \dfrac{4}{9} = 20\text{ cm}^2$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình thang $ABCD$ ($AB \parallel CD$), $AB = 4\text{ cm}, CD = 9\text{ cm}$, biết $\widehat{DAB} = \widehat{DBC}$. Chứng minh $\triangle ABD \backsim \triangle BDC$ và tính $BD$.

<details>
<summary>Đáp án</summary>

Vì $AB \parallel CD$ nên $\widehat{ABD} = \widehat{BDC}$ (so le trong).
Xét $\triangle ABD$ và $\triangle BDC$ có $\widehat{DAB} = \widehat{DBC}$ (GT) và $\widehat{ABD} = \widehat{BDC}$, suy ra $\triangle ABD \backsim \triangle BDC$ (g.g).
Suy ra $\dfrac{AB}{BD} = \dfrac{BD}{DC} \implies BD^2 = AB \cdot DC = 4 \cdot 9 = 36 \implies BD = 6\text{ cm}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trường hợp dùng nhiều nhất trong chứng minh hình học là **góc – góc (g.g)**: chỉ cần chỉ ra $2$ cặp góc bằng nhau!
- Tỉ số chu vi và tỉ số đường cao bằng $k$; tỉ số diện tích bằng **$k^2$**.
</div>
