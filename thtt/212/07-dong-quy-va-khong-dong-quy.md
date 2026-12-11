---
layout: thtt_article
title: "Đồng quy và không đồng quy"
slug: "07-dong-quy-va-khong-dong-quy"
section: "Tư duy toán học"
author: "Nguyễn Cảnh Toàn (Hà Nội)"
issue: 212
month: "2"
year: 1995
magazine_pages: "Bìa 3–4"
pages: "Bìa 3–4"
lang: vi
permalink: /thtt/212/07-dong-quy-va-khong-dong-quy/
---

Bạn có nhận thấy rằng toán học tiến lên theo con đường mở rộng từ những trường hợp đặc biệt ra thành những trường hợp tổng quát: từ công thức lượng giác trong tam giác vuông đến các công thức lượng giác trong tam giác thường, từ số hữu tỉ đến số thực, từ hình học Ơ-clít đến hình học phi Ơ-clít (mà hình học Ơ-clít chỉ là một trường hợp đặc biệt). Và bạn có chú ý rằng giữa cái «chung» và cái «riêng» vừa có mặt trái ngược nhau (tam giác vuông khác tam giác thường) vừa có mặt thống nhất với nhau (tam giác vuông cũng là một tam giác, chỉ đặc biệt ở chỗ có một góc bằng $90^\circ$). Những sự chú ý như vậy có thể dẫn bạn đến phát minh ra cái «mới» đấy.

Trong bài này, ta hãy thử mở rộng tính chất «đồng quy» của ba đường thẳng nào đó xuất phát từ ba đỉnh của một tam giác. Mở rộng như thế nào nhỉ? Có lẽ các bạn đã quá quen với cách nghĩ rằng «đồng quy» và «không đồng quy» là trái ngược nhau, nên cảm thấy khó khăn chăng? Nào, bây giờ bạn hãy thử nghĩ về phía «thống nhất» xem sao.

Cũng không khó gì lắm mà không thấy rằng ba đường không đồng quy tạo nên một tam giác có một diện tích $S$. Thế thì thấy ngay rằng «đồng quy» là trường hợp đặc biệt của «không đồng quy» khi $S = 0$ ($S = \infty$ khi hai trong ba đường song song với nhau và đường thứ ba cắt chúng).

Nhưng cách xem xét trên đây không phải là cách duy nhất. Chẳng hạn, trên *hình 1*, ta hãy xét ba đường $AD, BE, CF$ không đồng quy và tạo nên tam giác $LMN$. Trường hợp «đồng quy» sẽ là trường hợp đặc biệt của trường hợp trên khi:
$$\frac{\overline{MA}}{\overline{MD}} = \frac{\overline{NA}}{\overline{ND}}, \tag{1}$$
tức là $M$ trùng với $N$. Để đặc trưng trường hợp «đồng quy» bằng một số, ta có thể viết:
$$\frac{\overline{MA}}{\overline{MD}} : \frac{\overline{NA}}{\overline{ND}} = 1. \tag{2}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-24-dong-quy-h1.svg' | relative_url }}" alt="Hình 1 — Ba đường thẳng AD, BE, CF tạo thành tam giác LMN">
  <figcaption>Hình 1</figcaption>
</figure>

Như vậy, số
$$k = \frac{\overline{MA}}{\overline{MD}} : \frac{\overline{NA}}{\overline{ND}}$$
chỉ cho ta biết ba đường $AD, BE, CF$ có đồng quy ($k = 1$) hay không ($k \ne 1$). Đến đây, yêu cầu chặt chẽ về mặt toán học buộc ta phải đặt câu hỏi: *«Nếu ta xét những tỉ số kép (gọi là kép vì đó là tỉ số của hai tỉ số) tương tự trên $BE, CF$ thì ta có còn được cùng một số $k$ đó hay lại là những số $l, m$ khác $k$ nhưng khi $k = 1$ thì cũng có $l = m = 1$?»*

Vậy ta phải tính $k$ theo các tỉ số xác định các điểm $D, E, F$:
$$\frac{\overline{DB}}{\overline{DC}} = p, \qquad \frac{\overline{EC}}{\overline{EA}} = q, \qquad \frac{\overline{FA}}{\overline{FB}} = r,$$
rồi hoán vị vòng quanh các cụm chữ $ABC, DEF, LMN, pqr$ để có các tỉ số kép $l = \dfrac{\overline{NB}}{\overline{NE}} : \dfrac{\overline{LB}}{\overline{LE}}$ và $m = \dfrac{\overline{LC}}{\overline{LF}} : \dfrac{\overline{MC}}{\overline{MF}}$.

Từ $A, C$ và $D$, ta hạ các đường vuông góc $AA', CC'$ và $DD'$ xuống đường thẳng $BE$. Ta có:
$$\frac{\overline{NA}}{\overline{ND}} = \frac{\overline{AA'}}{\overline{DD'}} = \frac{\overline{AA'}}{\overline{CC'}} \cdot \frac{\overline{CC'}}{\overline{DD'}} = \frac{\overline{EA}}{\overline{EC}} \cdot \frac{\overline{CB}}{\overline{DB}} = \frac{1}{q} \cdot \frac{\overline{CD} + \overline{DB}}{\overline{DB}} = \frac{1}{q}\left(-\frac{1}{p} + 1\right) = \frac{p - 1}{pq}.$$

Bằng cách tính tương tự, ta có:
$$\frac{\overline{MA}}{\overline{MD}} = (1 - p)r.$$

Vậy:
$$\frac{\overline{MA}}{\overline{MD}} : \frac{\overline{NA}}{\overline{ND}} = -pqr.$$

Vế sau không thay đổi khi thực hiện hoán vị vòng quanh $p, q, r$. Vậy quả là $k = l = m = -pqr$.

Ta sẽ gọi số này là $k$ và có thể phát biểu:

**Định nghĩa.** Ba đường thẳng $AD, BE, CF$ xuất phát từ ba đỉnh $A, B, C$ của một tam giác sẽ gọi là *$k$-cắt nhau* khi chúng cắt các cạnh đối diện ở các điểm $D, E, F$ sao cho:
$$\frac{\overline{DB}}{\overline{DC}} \cdot \frac{\overline{EC}}{\overline{EA}} \cdot \frac{\overline{FA}}{\overline{FB}} = -k.$$

Như vậy «đồng quy» chỉ là trường hợp đặc biệt của $k$-cắt nhau khi $k = 1$. Khi này, theo định nghĩa trên, ta có ngay định lí Xê-va (Céva). Nếu áp dụng định lí Mê-lê-na-uýt (Ménélaüs) thì ta lại gói luôn được cả vào trong khái niệm «$k$-cắt nhau» trường hợp $D, E, F$ thẳng hàng (lúc đó $k = -1$).

### Mở rộng định lí về đường đối phân

Có khái niệm «$k$-cắt nhau» mở rộng khái niệm «đồng quy», ta hãy mở rộng định lí quen biết sau đây:

**Định lí 1.** Trong một tam giác, nếu ba đường thẳng lần lượt xuất phát từ ba đỉnh mà đồng quy thì ba đường đối phân của chúng *(hai đường đối phân là hai đường đối xứng với nhau qua phân giác của góc tạo bởi hai cạnh đồng quy với chúng tại cùng một đỉnh)* cũng đồng quy. *(Bạn nào chưa biết định lí 1 thì cứ chấp nhận và tốt hơn nữa, tự chứng minh lấy.)*

Để mở rộng định lí này, ta hãy xét đường đối phân $AD'$ của $AD$ *(hình 2)*. Gọi $I$ là chân đường phân giác, ta có các góc (định hướng) $\alpha, \beta$ như ở hình 2, vì $AI$ là phân giác chung của các góc $BAC$ và $DAD'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/212/figures/fig-25-dong-quy-h2.svg' | relative_url }}" alt="Hình 2 — Phân giác AI và cặp đường đối phân AD, AD'">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có:
$$p = \frac{\overline{DB}}{\overline{DC}} = \frac{\frac{1}{2}AB \cdot AD \sin(-\alpha)}{\frac{1}{2}AC \cdot AD \sin\beta} = -\frac{AB}{AC} \cdot \frac{\sin\alpha}{\sin\beta},$$
$$p' = \frac{\overline{D'B}}{\overline{D'C}} = \frac{\frac{1}{2}AB \cdot AD' \sin(-\beta)}{\frac{1}{2}AC \cdot AD' \sin\alpha} = -\frac{AB}{AC} \cdot \frac{\sin\beta}{\sin\alpha}.$$

Vậy $pp' = \left(\dfrac{AB}{AC}\right)^2$. Hoán vị vòng quanh, ta có:
$$qq' = \left(\frac{BC}{BA}\right)^2, \qquad rr' = \left(\frac{CA}{CB}\right)^2.$$

Do đó $(pqr)(p'q'r') = \left(\dfrac{AB \cdot BC \cdot CA}{AC \cdot BA \cdot CB}\right)^2 = 1$, hay $kk' = 1$ nếu đặt $k' = -p'q'r'$.

Ta có định lí:

**Định lí 2.** Trong một tam giác, nếu ba đường thẳng lần lượt xuất phát từ ba đỉnh mà $k$-cắt nhau thì các đối phân của chúng sẽ $k'$-cắt nhau với $k' = \dfrac{1}{k}$.

Định lí 1 là trường hợp đặc biệt của định lí 2 khi $k = 1$. Nếu $k = -1$ thì $k' = -1$, nên ta có thêm định lí:

**Định lí 3.** Trong một tam giác, nếu ba đường thẳng lần lượt xuất phát từ ba đỉnh, mà các chân (tức là giao điểm với đường thẳng chứa cạnh đối diện) thẳng hàng thì các đối phân của chúng cũng có các chân thẳng hàng.

---

Rõ ràng là ta đã có những phát minh nhỏ với vốn kiến thức phổ thông. Có được phát minh này là nhờ ta đã biết nhìn hai khái niệm «đồng quy» và «không đồng quy» vốn được coi như mâu thuẫn (trái ngược) với nhau theo một cách mới giúp thống nhất chúng lại với nhau (cả hai đều trở thành «$k$-cắt nhau»). Cách suy nghĩ kiểu như vậy nằm trong cái mà người ta gọi là «tư duy biện chứng». Ở đây, công đầu thuộc về *tư duy biện chứng* (giúp phát hiện vấn đề), *tư duy lôgic* đóng vai trò «thừa hành» (giúp giải quyết vấn đề), và *tư duy kĩ thuật* (làm dễ dàng việc giải quyết vấn đề, chẳng hạn thay việc so sánh $\dfrac{\overline{MA}}{\overline{MD}}$ và $\dfrac{\overline{NA}}{\overline{ND}}$ bằng nghiên cứu tỉ số $k$).

Như vậy, tư duy sáng tạo toán học là một sự tổng hợp hài hòa của nhiều loại tư duy. Nếu chỉ vùi đầu làm những bài toán khó thì chưa đủ để rèn luyện tư duy sáng tạo toán học; trong bài này, ta tự ra lấy bài toán xét mối quan hệ giữa $k$ và $k'$ và sau khi làm xong, ta phát minh ra định lí 3. Nói «phát minh» cũng không có gì quá đáng vì bạn cũng khó tìm ở đâu ra định lí đó.
