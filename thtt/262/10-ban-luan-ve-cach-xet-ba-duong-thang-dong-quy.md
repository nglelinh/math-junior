---
layout: thtt_article
title: "Bàn luận về cách xét ba đường thẳng đồng quy"
slug: "10-ban-luan-ve-cach-xet-ba-duong-thang-dong-quy"
section: "Diễn đàn dạy và học toán"
author: "Nguyễn Việt Hải (Hà Nội)"
issue: 262
month: "04"
year: 1999
magazine_pages: "20–21"
pages: "20–21"
lang: vi
permalink: /thtt/262/10-ban-luan-ve-cach-xet-ba-duong-thang-dong-quy/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Xuất phát từ một bài toán quen thuộc ở THCS:

**Bài toán 1.** Về phía ngoài $\triangle ABC$ dựng các tam giác đều $ABD, BCE, CAF$. Chứng minh rằng ba đường thẳng $AE, BF, CD$ đồng quy.

Bạn Nguyễn Văn Ban đã nêu ra *một bài toán thú vị* trong THTT số 253 (7/1998):

**Bài toán 2.** Về phía ngoài $\triangle ABC$ dựng các tam giác $ABD, BCE, CAF$ sao cho $AD = DB = BE = EC = CF = FA$. Hỏi ba đường thẳng $AE, BF, CD$ có đồng quy không?

Để tìm câu trả lời tác giả đặt $\triangle ABC$ trong mặt phẳng tọa độ Đêcác (Descartes) và sau khi viết phương trình các đường thẳng $AE, BF, CD$ ta thấy các giao điểm của từng cặp trong 3 đường thẳng trên rất gần nhau nhưng không trùng nhau. *Phản thí dụ bất ngờ* này cho phép kết luận: có trường hợp ba đường thẳng đang xét không đồng quy. Tác giả đề nghị bạn đọc tìm thêm lời giải khác cho bài toán này. Đề nghị đó ngay lập tức được nhiều bạn đọc hưởng ứng.

Bạn **Nguyễn Hữu Bình** (PTTH Tùng Thiện, Hà Tây) trong thư gửi về Tòa soạn đã đưa ra nhận xét:
1. Nếu $\triangle ABC$ cân thì ba đường thẳng đang xét đồng quy (do tính chất đối xứng của tam giác cân).
2. Đặt $\triangle ABC$ vuông tại $A$ trong mặt phẳng tọa độ Đêcác với $A(0, 0)$, $B(0, 4)$, $C(2, 0)$; $D(-\sqrt{21}, 2)$, $E(5, 4)$, $F(1, -2\sqrt{6})$ thì $AD = DB = BE = EC = CF = FA = 5$. Lúc đó tính toán được $AE, BF, CD$ không đồng quy.

Bạn **Mai Song** (Nga Sơn, Thanh Hóa) chọn $\triangle ABC$ vuông và dùng phương pháp tọa độ để chứng tỏ $AE, BF, CD$ không đồng quy bằng cách đơn giản hơn như sau: $A(0, 2)$, $B(0, 0)$, $C(4, 0)$, $D(-3, 1)$, $E(2, -\sqrt{6})$, $F(3, 3)$, $AD = DB = BE = EC = CF = FA = \sqrt{10}$.

Bạn **Lê Hữu Dũng** (PTTH Lê Quý Đôn, Đà Nẵng) cũng đưa ra khẳng định (1) ở trên, đồng thời nêu ra bài toán 3 và 4:

**Bài toán 3.** Về phía ngoài $\triangle ABC$ vuông ở $A$ dựng các tam giác $ABD, CAF$ sao cho $AD = DB = CF = FA = \dfrac{BC}{2}$. Gọi $E$ là trung điểm của $BC$. Tìm điều kiện để $AE, BF, CD$ đồng quy.

Tác giả dùng định lí Xêva và biến đổi lượng giác để rút ra điều kiện cần và đủ là $\triangle ABC$ cân ở $A$.

**Bài toán 4.** Về phía ngoài $\triangle ABC$ dựng các tam giác $ABD, BCE, CAF$ cân tại đỉnh $D, E, F$ và đồng dạng. Chứng minh rằng $AE, BF, CD$ đồng quy.

Bạn **Vũ Hoàng Thái** (ĐH BK Hà Nội) cũng nêu ra bài toán 4 và chỉ ra trong 5 trường hợp riêng thì bài toán này đúng.

Tôi xin góp phần bàn luận thêm về các bài toán dạng này. Trước hết dễ thấy rằng bài toán 1 là trường hợp riêng của bài toán 4, còn bài toán 4 và bài toán 3 là các trường hợp riêng của bài toán 2. Ta xét bài toán tổng quát hơn bài toán 2 nhưng hạn chế trong trường hợp các giao điểm của từng cặp trong ba đường thẳng $AE, BF, CD$ nằm bên trong $\triangle ABC$ (cách làm tương tự khi các giao điểm này nằm ngoài $\triangle ABC$).

**Bài toán 5.** Về phía ngoài $\triangle ABC$ dựng các tam giác $ABD, BCE, CAF$ sao cho các điểm $D, E, F$ theo thứ tự nằm bên trong các góc $ACB, BAC, CBA$. Tìm điều kiện để $AE, BF, CD$ đồng quy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/262/figures/dong-quy-bt5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5: các tam giác ABD, BCE, CAF dựng về phía ngoài tam giác ABC">
  <figcaption>Hình vẽ Bài toán 5</figcaption>
</figure>

**Giải.** Theo giả thiết $AE, BF, CD$ phải cắt các cạnh $BC, CA, AB$ tại $M, N, P$ theo thứ tự. Thế thì $AE, BF, CD$ đồng quy $\iff AM, BN, CP$ đồng quy
$$\iff \frac{MB}{MC} \cdot \frac{NC}{NA} \cdot \frac{PA}{PB} = 1. \qquad (1)$$
(Định lí Xêva khi 3 điểm $M, N, P$ nằm trên 3 cạnh của $\triangle ABC$.)

Kí hiệu $S(ABC)$ là diện tích $\triangle ABC$, các kí hiệu góc xem hình vẽ. Ta có:
$$\frac{MB}{MC} = \frac{S(BAE)}{S(CAE)} = \frac{BA \cdot BE \cdot \sin(B + B_1)}{CA \cdot CE \cdot \sin(C + C_2)}, \qquad (2)$$
$$\frac{NC}{NA} = \frac{S(CBF)}{S(ABF)} = \frac{CB \cdot CF \cdot \sin(C + C_1)}{AB \cdot AF \cdot \sin(A + A_2)}, \qquad (3)$$
$$\frac{PA}{PB} = \frac{S(ACD)}{S(BCD)} = \frac{AC \cdot AD \cdot \sin(A + A_1)}{BC \cdot BD \cdot \sin(B + B_2)}. \qquad (4)$$

Từ $(2)$, $(3)$, $(4)$ có:
$$(1) \iff \frac{AD \cdot BE \cdot CF}{AF \cdot BD \cdot CE} \cdot \frac{\sin(A + A_1)\sin(B + B_1)\sin(C + C_1)}{\sin(A + A_2)\sin(B + B_2)\sin(C + C_2)} = 1. \qquad (5)$$

Điều kiện $(5)$ là cần và đủ để $AE, BF, CD$ đồng quy trong bài toán 5. Nếu bắt $D, E, F$ bị ràng buộc bởi các điều kiện nào đó thì đẳng thức $(5)$ sẽ đơn giản hơn.

Trong bài toán 2 khi cho điều kiện $AD = DB = BE = EC = CF = FA$ thì $\hat{B}_2 = \hat{A}_1$, $\hat{C}_2 = \hat{B}_1$, $\hat{A}_2 = \hat{C}_1$, lúc đó $(5)$ trở thành:
$$\frac{\sin(A + A_1)\sin(B + B_1)\sin(C + C_1)}{\sin(A + C_1)\sin(B + A_1)\sin(C + B_1)} = 1. \qquad (6)$$

Điều kiện $(6)$ là cần và đủ để $AE, BF, CD$ đồng quy trong bài toán 2 khi $AE, BF, CD$ phải cắt 3 cạnh của $\triangle ABC$.

Áp dụng vào bài toán 3, trong đó $\hat{B}_1 = 0$ và $\hat{A} = 90^\circ$ ta đưa điều kiện $(6)$ về cách giải của bạn Lê Hữu Dũng. Ta cũng thấy điều kiện $\triangle ABC$ có 1 góc vuông không có tác dụng quyết định làm đơn giản $(6)$ mà chỉ góp phần tính toán nhanh gọn hơn khi dùng phương pháp tọa độ.

Trong bài toán 4 do các tam giác $ABD, BCE, CAF$ cân tại $D, E, F$ nên $\dfrac{AD}{BD} \cdot \dfrac{BE}{CE} \cdot \dfrac{CF}{AF} = 1$, mặt khác $\hat{A}_1 = \hat{A}_2 = \hat{B}_1 = \hat{B}_2 = \hat{C}_1 = \hat{C}_2$ nên tỉ số của tích các $\sin$ ở vế trái $(5)$ cũng bằng $1$, suy ra điều kiện $(5)$ thỏa mãn, nghĩa là $AE, BF, CD$ đồng quy.

Như vậy trong bài toán 2 xét ba đường thẳng đồng quy, nếu phương pháp tọa độ giúp ta tính toán để khẳng định rằng tồn tại trường hợp ba đường thẳng đang xét không đồng quy thì phương pháp suy diễn lôgic dựa vào hình vẽ trực quan cho ta cách nhìn tổng quát, hệ thống về các bài toán 1, 2, 3, 4, 5, 6 và tìm được điều kiện cần và đủ để 3 đường thẳng đang xét là đồng quy. Các bạn hãy tìm xem điều kiện $(5)$ hoặc $(6)$ có thể áp dụng cho các trường hợp khác nữa không? Mời các bạn giải tiếp hai bài toán cùng loại:

**Bài toán 6.** Về phía ngoài $\triangle ABC$ có 3 góc nhọn dựng ba tam giác đồng dạng $ABD, BCE, CAF$, trong đó $\angle ABD = \angle CBE = \angle AFC$; $\angle BAD = \angle CAF = \angle BEC$. Chứng minh rằng các đường thẳng $AE, BF, CD$ đồng quy.

**Bài toán 7.** Về phía ngoài $\triangle ABC$ dựng các tam giác $ABD, BCE, CAF$ sao cho $AD = DB = BE = EC = CF = FA$ và các điểm $A, B, C$ theo thứ tự nằm trên các đường thẳng $FD, DE, EF$. Chứng minh rằng $AE, BF, CD$ đồng quy.
