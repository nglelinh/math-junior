---
layout: thtt_article
title: "Hai cách chứng minh cho định lí Brianchon"
slug: "06-hai-cach-chung-minh-cho-dinh-li-brianchon"
section: "Từ kho tàng toán học"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 355
month: "01"
year: 2007
magazine_pages: "9–11"
pages: "9–11"
lang: vi
permalink: /thtt/355/06-hai-cach-chung-minh-cho-dinh-li-brianchon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/photos/banner-kho-tang.webp' | relative_url }}" alt="Chuyên mục Từ kho tàng toán học">
</figure>

**Lời tòa soạn.** *Định lí Brianchon (Briăngsông) là một định lí hình học nổi tiếng. Định lí này đã được giới thiệu ở một số cuốn sách chuyên khảo về hình học xạ ảnh. Tuy nhiên phép chứng minh nó không được "sơ cấp" cho lắm! Thể theo nguyện vọng của một số giáo viên và học sinh, chúng tôi xin giới thiệu bài viết về hai cách chứng minh "sơ cấp" định lí Brianchon trong trường hợp đường conic là đường tròn.*

Như chúng ta đều biết trong hình học phẳng có một định lí nổi tiếng (tuy không đưa vào sách giáo khoa hình học ở trường phổ thông) đã được nhà triết học và nhà toán học người Pháp Blaise Pascal (1623–1662) tìm ra ở tuổi 16. Đó là định lí có nội dung sau, gọi là *định lí Pascal*:

*Nếu tất cả sáu đỉnh của một lục giác nằm trên một đường tròn và ba cặp cạnh đối diện giao nhau thì ba điểm đó thẳng hàng.*

Gần hai thế kỉ sau, C.J. Brianchon (1760–1854) đã phát hiện một định lí rất thú vị mà chúng ta gọi là *định lí Brianchon* (có mối liên hệ phảng phất với định lí Pascal), trong đó đòi hỏi một lục giác phải ngoại tiếp một conic. Chứng minh của Brianchon sử dụng "nguyên tắc đối ngẫu" của điểm và đường thẳng mà kiến thức này thuộc vào bộ môn *Hình học xạ ảnh*. Tuy nhiên, trong trường hợp khi conic là một đường tròn thì việc nghiên cứu để có một phép chứng minh "sơ cấp" lại trở thành một vấn đề thách thức. Sự thách thức này đã được một nhà toán học Nga là A.S. Smogorzhevski để tâm và trả lời hết sức có kết quả trong cuốn sách của ông đã được dịch ra ở Mỹ có nhan đề tiếng Anh là *"The Ruler in Geometrical Construction"* của Nhà xuất bản Blaisdell, 1961, New York.

Sau đây chúng tôi sẽ giới thiệu hai cách chứng minh "sơ cấp" định lí Brianchon trong trường hợp conic là một đường tròn. Nhắc lại:

**Định lí.** *Nếu tất cả sáu cạnh của một lục giác tiếp xúc với một đường tròn thì ba đường chéo chính[^1] của lục giác đó đồng quy (hoặc có thể song song).*

[^1]: Đường chéo chính của một lục giác là đoạn thẳng nối hai đỉnh đối diện mà nếu đánh số thì đó là cặp đỉnh $A_i, A_{i+3}$ khi lục giác được kí hiệu là $A_1A_2A_3A_4A_5A_6$ với quy ước $A_7 = A_1$.

### 1. Cách chứng minh thứ nhất của A.S. Smogorzhevski (Phương pháp tổng hợp)

Trước khi đi vào chi tiết, chúng ta hãy chứng minh bổ đề sau đây.

**Bổ đề 1.** *Giả sử $X'$ và $Y'$ là hai điểm trên các tiếp tuyến tại $X$ và $Y$ với một đường tròn ($X', Y'$ nằm về cùng một phía đối với đường tròn, và nằm về cùng một phía so với đường thẳng $XY$) sao cho $XX' = YY'$. Thế thì có một đường tròn thứ hai tiếp xúc với $XX'$ và $YY'$ theo thứ tự ở $X'$ và $Y'$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/brianchon-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bổ đề 1 về hai đường tròn tiếp xúc XX' và YY'">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Thật vậy, toàn bộ hình vẽ (h. 1) có một trục đối xứng là đường trung trực của đoạn thẳng $XY$, đồng thời cũng là đường trung trực của đoạn $X'Y'$ và là một đường kính của đường tròn đã cho. Cả hai đường vuông góc với $XX'$ và $YY'$ ở $X'$ và $Y'$ đều gặp trục đối xứng này ở cùng một điểm, vì vậy điểm này phải là tâm của đường tròn tiếp xúc với $XX'$ và $YY'$ tương ứng ở $X'$ và $Y'$. $\square$

Bây giờ chúng ta đi vào phép chứng minh của Smogorzhevski cho định lí Brianchon (đối với trường hợp conic là đường tròn).

Gọi $M, N, P, Q, R$ và $S$ lần lượt là các tiếp điểm của sáu tiếp tuyến $AB, BC, CD, DE, EF$ và $FA$ là các cạnh của lục giác $ABCDEF$ ngoại tiếp một đường tròn $(\Gamma)$ nào đó (h. 2). Để cho đơn giản (trong việc theo dõi hình vẽ và trong lập luận) chúng ta giả sử rằng $ABCDEF$ là một lục giác "lồi" sao cho cả ba đường chéo chính $AD, BE$ và $CF$ đều cắt đường tròn nội tiếp lục giác. Trên các tia đối của các tia $BA, BC, DC, DE, FE$ và $FA$ ta lần lượt lấy các điểm $M', N', P', Q', R'$ và $S'$ sao cho $MM' = NN' = PP' = QQ' = RR' = SS' (= l)$ (trong đó $l$ là một độ dài thích hợp nào đó), rồi dựng các đường tròn $(O_1)$ (tiếp xúc với $MM'$ và $QQ'$ tương ứng ở $M'$ và $Q'$), $(O_2)$ (tiếp xúc với $NN'$ và $RR'$ tương ứng ở $N'$ và $R'$) và $(O_3)$ (tiếp xúc với $PP'$ và $SS'$ tương ứng ở $P'$ và $S'$) phù hợp với bổ đề nói trên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/brianchon-hinh-2.svg' | relative_url }}" alt="Hình 2 — Lục giác ABCDEF ngoại tiếp (Γ) và ba đường tròn (O1), (O2), (O3)">
  <figcaption>Hình 2</figcaption>
</figure>

Do $AM = AS$ và $MM' = SS'$ nên $AM' = AS'$. Lại do $DQ = DP$ và $QQ' = PP'$ nên $DQ' = DP'$. Từ đó suy ra cả hai điểm $A$ và $D$ đều có cùng phương tích đối với hai đường tròn $(O_1)$ và $(O_3)$. Vì vậy đường thẳng $AD$ là *trục đẳng phương* của hai đường tròn này. Một cách tương tự, $BE$ là trục đẳng phương của hai đường tròn $(O_1)$ và $(O_2)$ và $CF$ là trục đẳng phương của hai đường tròn $(O_2)$ và $(O_3)$. Vì các trục đẳng phương của ba đường tròn $(O_i)$ ($i = 1, 2, 3$) đôi một phân biệt nên chúng *đồng quy hoặc song song*. Như chúng ta đã chỉ ra ở trên, các đường chéo chính của lục giác ngoại tiếp $ABCDEF$ là các trục đẳng phương của ba đường tròn. Vì các đường chéo này hiển nhiên là không thể trùng nhau nên các đường tròn không có cùng một trục đẳng phương, vậy việc chứng minh đã hoàn tất. $\square$

*Chú thích:* Định lí đảo của định lí này thuộc vào lĩnh vực của bộ môn Hình học xạ ảnh.

### 2. Cách chứng minh thứ hai của tác giả bài viết này (Phương pháp vectơ)

Chứng minh này đòi hỏi sử dụng định lí Pascal, ngoài ra cần đến bổ đề sau đây.

**Bổ đề 2.** *Giả sử $O$ và $A$ là hai điểm cố định phân biệt trong mặt phẳng. Thế thì tập hợp những điểm $U$ trong mặt phẳng sao cho $\overrightarrow{OA} \cdot \overrightarrow{OU} = p$ ($p \ne 0$ là một số thực cho trước) là một đường thẳng $a$, vuông góc với $OA$ ở điểm $H$ được xác định bởi $\overline{OA} \cdot \overline{OH} = p$.*

**Chứng minh.** Thật vậy, gọi $H$ là hình chiếu của $U$ trên $OA$, ta có $\overrightarrow{OA} \cdot \overrightarrow{OU} = \overrightarrow{OA} \cdot \overrightarrow{OH} = \overline{OA} \cdot \overline{OH}$.

Suy ra $\overrightarrow{OA} \cdot \overrightarrow{OU} = p \Leftrightarrow \overline{OA} \cdot \overline{OH} = p \Leftrightarrow UH \perp OA$ tại $H$ cố định. Suy ra tập hợp những điểm $U$ là đường thẳng $a$. $\square$

Bây giờ ta sử dụng Bổ đề 2 để chứng minh định lí Brianchon. Giả sử lục giác (lồi) $ABCDEF$ ngoại tiếp đường tròn $(O; r)$ và các cạnh $AB, BC, CD, DE, EF, FA$ tiếp xúc với $(O; r)$ lần lượt ở các điểm $M, N, P, Q, R, S$ (h. 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/355/figures/brianchon-hinh-3.svg' | relative_url }}" alt="Hình 3 — Chứng minh định lí Brianchon bằng phương pháp vectơ và định lí Pascal">
  <figcaption>Hình 3</figcaption>
</figure>

Ta thấy $MNPQRS$ là một lục giác (lồi) nội tiếp $(O; r)$. Theo định lí Pascal, các cặp cạnh đối diện $SM, PQ$; $MN, QR$ và $NP, RS$ giao nhau theo ba điểm $X, Y, Z$ thẳng hàng. Gọi $A'$ và $D'$ tương ứng là trung điểm của $SM$ và $PQ$, thế thì dễ thấy rằng $OA \perp SM = A'$ và $OD \perp PQ = D'$. Theo bổ đề 2 thì đường thẳng $SM$ và đường thẳng $PQ$ lần lượt là quỹ tích những điểm $U$ và $V$ sao cho $\overrightarrow{OA} \cdot \overrightarrow{OU} = r^2 = \overrightarrow{OD} \cdot \overrightarrow{OV}$. Từ $X$ là giao điểm của hai đường thẳng $SM$ và $PQ$ nên ta có

$$\overrightarrow{OA} \cdot \overrightarrow{OX} = \overrightarrow{OA} \cdot \overrightarrow{OA'} = r^2 = \overrightarrow{OD} \cdot \overrightarrow{OD'} = \overrightarrow{OD} \cdot \overrightarrow{OX}.$$

Suy ra $\overrightarrow{AD} \cdot \overrightarrow{OX} = 0$, do đó $OX$ vuông góc với $AD$ ở hình chiếu $O_1$ của $O$ trên $AD$. Vì vậy, nếu $I$ là một điểm bất kì trên đường thẳng $AD$ thì $\overrightarrow{OX} \cdot \overrightarrow{OI} = \overrightarrow{OX} \cdot \overrightarrow{OO_1} = r^2$. Theo bổ đề 2, đường thẳng $AD$ là quỹ tích những điểm $I$ sao cho $\overrightarrow{OX} \cdot \overrightarrow{OI} = r^2$. Chứng minh tương tự, ta đi đến kết luận: Các đường thẳng $AD, BE$ và $CF$ theo thứ tự là quỹ tích những điểm $I, J$ và $K$ trong mặt phẳng sao cho:

$$\overrightarrow{OX} \cdot \overrightarrow{OI} = \overrightarrow{OX} \cdot \overrightarrow{OO_1} = r^2 = \overrightarrow{OY} \cdot \overrightarrow{OJ} = \overrightarrow{OY} \cdot \overrightarrow{OO_2} = \overrightarrow{OZ} \cdot \overrightarrow{OK} = \overrightarrow{OZ} \cdot \overrightarrow{OO_3}$$

trong đó $O_1, O_2$ và $O_3$ là hình chiếu (vuông góc) của $O$ lần lượt trên $AD, BE$ và $CF$.

Vì $ABCDEF$ là một lục giác lồi nên các cặp điểm $B, C$ và $E, F$ nằm khác phía nhau đối với $AD$ và do đó $AD$ không song song với $BE$. Gọi $T$ là giao điểm của $AD$ và $BE$, ta có $\overrightarrow{OX} \cdot \overrightarrow{OT} = r^2 = \overrightarrow{OY} \cdot \overrightarrow{OT}$. Từ đó suy ra $\overrightarrow{XY} \cdot \overrightarrow{OT} = 0$, nên đường thẳng $XY$ vuông góc với $OT$ ở điểm $T'$ xác định bởi $\overrightarrow{OT} \cdot \overrightarrow{OT'} = r^2$.

Mặt khác, theo định lí Pascal thì $X, Y, Z$ thẳng hàng nên $\overrightarrow{OZ} \cdot \overrightarrow{OT} = r^2$.

Vậy điểm $T$ nằm trên đường thẳng $CF$, hay ba đường thẳng $AD, BE$ và $CF$ đồng quy ở một điểm $T$ nào đó, ta được đpcm. $\square$

### 3. Nhận xét

Phương pháp tổng hợp mà Smogorzhevski đã sử dụng để chứng minh định lí Brianchon rõ ràng là một lời giải *độc đáo*, khá *ngắn gọn*. Tuy nhiên, lời giải này đòi hỏi sự sáng tạo khá bất ngờ để dựng ra được hình phụ gồm ba đường tròn. Phân tích kĩ hơn nữa, chúng ta thấy rằng trong chứng minh này Smogorzhevski đã sử dụng *phương pháp quỹ tích* (liên quan đến trục đẳng phương). Cách chứng minh thứ hai của tác giả bài viết này đòi hỏi sử dụng vectơ và định lí Pascal, tuy dài hơn nhưng không phải dựng thêm nhiều hình phụ (ngoài lục giác được xét chỉ xét thêm một lục giác nội tiếp $MNPQRS$ đã có sẵn trong hình vẽ). Ngoài ra, chúng ta dễ nhận thấy hơn là *phương pháp quỹ tích* đã được quán triệt từ đầu đến cuối nhưng thông qua công cụ vectơ mà thôi.

---

> **Đã phát hành cuốn ĐÓNG TẬP CẢ NĂM 2006 THTT**
>
> Khi tờ THTT này đến tay bạn thì cũng là lúc cuốn Đóng tập cả năm 2006 Toán học và Tuổi trẻ bằng bìa cứng cũng bắt đầu phát hành. Đây là cách để lưu giữ tạp chí tốt nhất, có hệ thống đối với các thư viện, các thầy cô giáo và các bạn yêu Toán. Giá bán 65.000 đồng. Liên hệ: ĐT/FAX: 04.5144272; Email: toanhoctt@yahoo.com. — *THTT*
