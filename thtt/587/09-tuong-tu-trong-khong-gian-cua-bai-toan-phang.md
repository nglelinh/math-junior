---
layout: thtt_article
title: "Tương tự trong không gian của bài toán phẳng"
slug: "tuong-tu-trong-khong-gian-cua-bai-toan-phang"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (Hà Nội)"
issue: 587
month: 5
year: 2026
magazine_pages: "41–43"
pages: "41–43"
lang: vi
permalink: /thtt/587/tuong-tu-trong-khong-gian-cua-bai-toan-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

Có những bài toán phẳng mà việc giải chúng khá đơn giản nhưng việc giải bài toán tương tự trong không gian của chúng lại rất phức tạp. Bài báo này xin giới thiệu một bài toán phẳng như vậy.

Để cho bạn đọc tiện theo dõi, sau đây xin giới thiệu một số kí hiệu thường gặp:

- $$(ABC)$$: mặt phẳng đi qua ba điểm $$A, B, C$$.
- $$S_{ABC}$$: diện tích tam giác $$ABC$$.
- $$V_{ABCD}$$: thể tích tứ diện $$ABCD$$.
- $$\vec{a} \cdot \vec{b}$$: tích vô hướng của hai vectơ $$\vec{a}, \vec{b}$$.
- $$[\vec{a}, \vec{b}]$$: tích có hướng của hai vectơ $$\vec{a}, \vec{b}$$.
- $$(m, n)$$: góc giữa hai đường thẳng $$m, n$$.
- $$((P), (Q))$$: góc giữa hai mặt phẳng $$(P), (Q)$$.
- $$(OA)$$: góc nhị diện cạnh $$OA$$ của tứ diện $$OABC$$.
- $$(\Delta, (P))$$: góc giữa đường thẳng $$\Delta$$ và mặt phẳng $$(P)$$.

**Bài toán 1.** *Cho tam giác $$OAB$$. Điểm $$M$$ thuộc đoạn $$AB$$. Các điểm $$X, Y$$ theo thứ tự thuộc $$OB, OA$$ sao cho $$MX, MY$$ theo thứ tự song song với $$OA, OB$$. Các điểm $$U, V$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên $$OB, OA$$. Chứng minh rằng $$S_{MXY} \ge S_{MUV}$$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art09-fig01.svg' | relative_url }}" alt="Hình 1 — Bài toán 1">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Dễ thấy $$\widehat{XMY} = \widehat{AOB} = 180^\circ - \widehat{UMV}$$, $$MX \ge MU$$, $$MY \ge MV$$ (Hình 1). Do đó:

$$S_{MXY} = \frac{1}{2}MX \cdot MY \cdot \sin\widehat{XMY} \ge \frac{1}{2}MU \cdot MV \cdot \sin\widehat{UMV} = S_{MUV}.$$

Vậy $$S_{MXY} \ge S_{MUV}$$. Đẳng thức xảy ra $$\Leftrightarrow MX = MU, MY = MV \Leftrightarrow MU \parallel OA, MV \parallel OB \Leftrightarrow \widehat{AOB} = 90^\circ$$.

Bài toán sau đây là tương tự trong không gian của bài toán 1 và việc giải nó không hề đơn giản.

**Bài toán 2.** *Cho tứ diện $$OABC$$. Điểm $$M$$ thuộc tam giác $$ABC$$. Các điểm $$X, Y, Z$$ theo thứ tự thuộc các mặt $$(OBC), (OCA), (OAB)$$ sao cho $$MX, MY, MZ$$ theo thứ tự song song với $$OA, OB, OC$$. Các điểm $$U, V, W$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên các mặt phẳng $$(OBC), (OCA), (OAB)$$. Chứng minh rằng $$V_{MXYZ} \ge V_{MUVW}$$.*

**Lời giải.** Ta cần có hai bổ đề.

**Bổ đề 1.** *Cho hai tứ diện $$OABC$$ và $$OXYZ$$ sao cho $$OX, OY, OZ$$ theo thứ tự vuông góc với các mặt phẳng $$(OBC), (OCA), (OAB)$$. Khi đó:*

$$\frac{V_{OABC}}{V_{OXYZ}} = \frac{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}}{OX \cdot OY \cdot OZ \cdot \sin(OC)}.$$

*Chứng minh.* Dễ thấy $$V_{OABC} = \dfrac{1}{6}\left\vert[\overrightarrow{OA}, \overrightarrow{OB}] \cdot \overrightarrow{OC}\right\vert$$ và $$V_{OXYZ} = \dfrac{1}{6}\left\vert[\overrightarrow{OX}, \overrightarrow{OY}] \cdot \overrightarrow{OZ}\right\vert$$.

Rõ ràng $$[\overrightarrow{OA}, \overrightarrow{OB}] \perp (OAB)$$, $$[\overrightarrow{OX}, \overrightarrow{OY}] \perp (OXY)$$. Từ đó, chú ý rằng $$OX, OY, OZ$$ theo thứ tự vuông góc với các mặt phẳng $$(OBC), (OCA), (OAB)$$, suy ra $$[\overrightarrow{OA}, \overrightarrow{OB}] \parallel \overrightarrow{OZ}$$, $$[\overrightarrow{OX}, \overrightarrow{OY}] \parallel \overrightarrow{OC}$$.

Do đó các góc giữa hai vectơ $$([\overrightarrow{OA}, \overrightarrow{OB}], \overrightarrow{OC})$$ và $$([\overrightarrow{OX}, \overrightarrow{OY}], \overrightarrow{OZ})$$ hoặc bằng nhau hoặc bù nhau. Điều đó có nghĩa là:

$$\left|\cos\left([\overrightarrow{OA}, \overrightarrow{OB}], \overrightarrow{OC}\right)\right| = \left|\cos\left([\overrightarrow{OX}, \overrightarrow{OY}], \overrightarrow{OZ}\right)\right|.$$

Mặt khác, vì $$OX, OY$$ theo thứ tự vuông góc với các mặt phẳng $$(OBC), (OCA)$$ nên góc giữa hai đường thẳng $$(OX, OY)$$ và góc giữa hai mặt phẳng $$((OCA), (OCB))$$ bằng nhau. Vậy chú ý rằng giữa hai đường thẳng $$(OX, OY)$$ và góc giữa hai tia $$OX, OY$$ hoặc bằng nhau hoặc bù nhau; góc giữa hai mặt phẳng $$(OCA), (OCB)$$ và góc nhị diện $$(OC)$$ hoặc bằng nhau hoặc bù nhau, ta có:

$$\frac{V_{OABC}}{V_{OXYZ}} = \frac{S_{OAB} \cdot OC}{S_{OXY} \cdot OZ} = \frac{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}}{OX \cdot OY \cdot OZ \cdot \sin\widehat{XOY}} = \frac{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}}{OX \cdot OY \cdot OZ \cdot \sin(OC)}.$$

*Chú ý.* Bổ đề 1 cho chúng ta một cách chứng minh khác của kết quả đẹp sau, nó thường được gọi là *định lí sin cho góc tam diện*:

$$\frac{\sin\widehat{BOC}}{\sin(OA)} = \frac{\sin\widehat{COA}}{\sin(OB)} = \frac{\sin\widehat{AOB}}{\sin(OC)}.$$

**Bổ đề 2.** *Cho tứ diện $$OABC$$. $$X, Y, Z$$ theo thứ tự là hình chiếu vuông góc của $$A, B, C$$ xuống các mặt phẳng $$(OBC), (OCA), (OAB)$$. Khi đó:*

$$\frac{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}}{AX \cdot BY \cdot CZ \cdot \sin(OC)} \ge 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art09-fig02.svg' | relative_url }}" alt="Hình 2 — Chứng minh Bổ đề 2">
  <figcaption>Hình 2</figcaption>
</figure>

*Chứng minh.* (Hình 2) Gọi $$(P)$$ là một mặt phẳng vuông góc với $$OC$$; $$H, K$$ theo thứ tự là hình chiếu vuông góc của $$A, B$$ trên $$OC$$. Qua phép chiếu vuông góc xuống mặt phẳng $$(P)$$, $$A, B, C$$ theo thứ tự biến thành $$A', B', C'$$ và $$O, H, K$$ cùng biến thành $$C'$$. Dễ thấy $$AA'C'H, BB'C'K$$ là các hình chữ nhật. Vì $$CO, CZ$$ theo thứ tự vuông góc với các mặt phẳng $$(P), (OAB)$$ nên góc giữa hai đường thẳng $$(CO, CZ)$$ và góc giữa hai mặt phẳng $$((P), (OAB))$$ bằng nhau, gọi số đo của chúng là $$\varphi$$. Vậy chú ý rằng $$\triangle COZ$$ vuông tại $$Z$$, ta có:

$$\frac{CZ}{CO} = \cos\varphi = \frac{S_{C'A'B'}}{S_{OAB}} = \frac{C'A' \cdot C'B' \sin\widehat{A'C'B'}}{OA \cdot OB \sin\widehat{AOB}} = \frac{HA \cdot KB \sin(OC)}{OA \cdot OB \sin\widehat{AOB}}.$$

Từ đó, chú ý rằng $$AX \le AH$$, $$BY \le BK$$, suy ra:

$$\frac{AX \cdot BY \cdot CZ \cdot \sin(OC)}{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}} \le \frac{HA \cdot KB \cdot CZ \cdot \sin(OC)}{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}} = \cos^2\varphi \le 1.$$

Điều đó có nghĩa là $$\dfrac{OA \cdot OB \cdot OC \cdot \sin\widehat{AOB}}{AX \cdot BY \cdot CZ \cdot \sin(OC)} \ge 1$$. Đẳng thức xảy ra $$\Leftrightarrow AX = AH, BY = BK, \cos\varphi = 1 \Leftrightarrow OA, OB, OC$$ đôi một vuông góc $$\Leftrightarrow OABC$$ là góc tam diện vuông.

*Chú ý.* Vì $$\sin(CO, (AOB)) = \dfrac{CZ}{CO} = \dfrac{HA \cdot KB \sin(OC)}{OA \cdot OB \sin\widehat{AOB}} = \sin\widehat{COA}\sin\widehat{COB} \cdot \dfrac{\sin(OC)}{\sin\widehat{AOB}}$$ nên theo định lí sin cho góc tam diện, ta có kết quả đẹp sau (tạm gọi là *định lí sin mở rộng cho góc tam diện*):

$$\frac{\sin\widehat{BOC}}{\sin(OA)} = \frac{\sin\widehat{COA}}{\sin(OB)} = \frac{\sin\widehat{AOB}}{\sin(OC)} = \frac{\sin\widehat{AOB}\sin\widehat{AOC}}{\sin(AO, (BOC))} = \frac{\sin\widehat{BOC}\sin\widehat{BOA}}{\sin(BO, (COA))} = \frac{\sin\widehat{COA}\sin\widehat{COB}}{\sin(OC, (AOB))}.$$

**Trở lại giải bài toán 2.** (Hình 3)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art09-fig03.svg' | relative_url }}" alt="Hình 3 — Giải Bài toán 2">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $$U', V', W'$$ theo thứ tự là hình chiếu của $$X, Y, Z$$ trên các mặt phẳng $$(MYZ), (MZX), (MXY)$$. Vì $$MX, MY, MZ$$ theo thứ tự song song với $$OA, OB, OC$$ nên các mặt phẳng $$(MYZ), (MZX), (MXY)$$ theo thứ tự song song với các mặt phẳng $$(OBC), (OCA), (OAB)$$. Từ đó, chú ý rằng $$U, V, W, U', V', W'$$ theo thứ tự là hình chiếu vuông góc của $$M, M, M, X, Y, Z$$ xuống các mặt phẳng $$(OBC), (OCA), (OAB), (MYZ), (MZX), (MXY)$$, suy ra $$MUXU', MVYV', MWZW'$$ là các hình chữ nhật.

Do đó $$MU = XU'$$, $$MV = YV'$$, $$MW = ZW'$$.

Vậy, chú ý rằng $$MU, MV, MW$$ theo thứ tự vuông góc với các mặt phẳng $$(MYZ), (MZX), (MXY)$$, áp dụng các bổ đề 1 và 2 cho các tứ diện $$MXYZ$$ và $$MUVW$$, ta có:

$$\frac{V_{MXYZ}}{V_{MUVW}} = \frac{MX \cdot MY \cdot MZ}{MU \cdot MV \cdot MW} \cdot \frac{\sin\widehat{XMY}}{\sin(MZ)} = \frac{MX \cdot MY \cdot MZ}{XU' \cdot YV' \cdot ZW'} \cdot \frac{\sin\widehat{XMY}}{\sin(MZ)} \ge 1.$$

Điều đó có nghĩa là $$V_{MXYZ} \ge V_{MUVW}$$. Đẳng thức xảy ra $$\Leftrightarrow$$ tam diện $$MUVW$$ là tam diện vuông $$\Leftrightarrow OABC$$ là tam diện vuông.

Giải bài toán tương tự không gian của một bài toán phẳng là một công việc rất thú vị nhưng cũng đầy thách thức. Để kết thúc bài viết này, xin giới thiệu một bài toán phẳng và bài toán tương tự không gian của nó, xem như một bài tập.

**Bài toán 3.** *Cho tam giác $$ABC$$, $$M$$ là một điểm nằm trong tam giác. $$X, Y, Z$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên $$BC, CA, AB$$. Chứng minh rằng $$S_{XYZ} \le \dfrac{1}{4}S_{ABC}$$.*

**Bài toán 4.** *Cho tứ diện $$ABCD$$, $$M$$ là một điểm nằm trong tứ diện. $$X, Y, Z, T$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên các mặt $$(BCD), (CDA), (DAB), (ABC)$$. Chứng minh rằng $$V_{XYZT} \le \dfrac{1}{27}V_{ABCD}$$.*
