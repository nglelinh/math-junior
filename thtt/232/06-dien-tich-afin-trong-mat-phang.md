---
layout: thtt_article
title: "Diện tích a-fin trong mặt phẳng"
slug: "06-dien-tich-afin-trong-mat-phang"
section: "Chuyên đề toán học"
author: "Nguyễn Thúc Hào (Hà Nội)"
issue: 232
month: "10"
year: 1996
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/232/06-dien-tich-afin-trong-mat-phang/
---

Trong hình học phổ thông, khái niệm *khoảng cách giữa hai điểm* (hay độ dài của một đoạn thẳng), cũng như khái niệm *số đo góc*, cho phép ta nói đến hình *bằng nhau* và phép dời hình. Phép dời hình (còn gọi là *phép đẳng cự*) là phép biến hình bảo toàn khoảng cách giữa hai điểm (cũng như số đo một góc). Nếu trong hình học phổ thông, ta loại trừ mọi tính chất liên quan đến khoảng cách, số đo góc, phép dời hình (hình bằng nhau), thì phần còn lại là *hình học a-fin*. Hình học a-fin công nhận các khái niệm ban đầu về *điểm*, *đường thẳng*, *tính song song* của đường thẳng (định đề Ơ-clit) và *tỉ số đơn* của $3$ điểm thẳng hàng $A, B, C$ xác định như sau. Do $A, B, C$ thẳng hàng nên tồn tại một số thực $\rho$ sao cho:
$$\overrightarrow{CA} = \rho \cdot \overrightarrow{CB}$$
và $\rho$ gọi là *tỉ số đơn* của $3$ điểm $A, B, C$ (theo thứ tự), kí hiệu:
$$\rho = (A, B, C).$$

Các phép biến afin bảo toàn các tính chất và khái niệm thuộc hình học afin, trong đó có tỉ số đơn.

Sau đây, chúng tôi nêu thêm một khái niệm được bảo toàn qua phép biến afin, đó là khái niệm *diện tích afin*. Trước hết xin nói đến:

## I. Phép biến tuyến tính của vectơ

Ta quy ước với nhau về kí hiệu như sau:
1. Dành chữ Hi Lạp ($\alpha, \beta, \dots$) chỉ *các số thực*.
2. Dành chữ La tinh không viết hoa ($a, b, c, \dots$) chỉ *vectơ*.
3. Dành chữ La tinh kiểu chữ in hoa ($A, B, M, \dots$) chỉ *các điểm*.

Ví dụ: số $\alpha$, vectơ $x$, điểm $A$.

Bây giờ giả sử có một phép biến vectơ $x$ thành vectơ $x'$:
$$x \xmapsto{\;f\;} x' = f(x).$$

Phép biến $f(x)$ gọi là tuyến tính khi thỏa mãn hai điều kiện:
$$f(\alpha x) = \alpha f(x) \quad \forall \alpha, x,$$
$$f(x + y) = f(x) + f(y) \quad \forall x, y.$$

Quy về tọa độ theo một cơ sở $\{e_1, e_2\}$, ta viết:
$$x = \xi e_1 + \eta e_2, \qquad x' = \xi' e_1 + \eta' e_2, \tag{1}$$
thì ta có:
$$x' = f(\xi e_1 + \eta e_2) \implies \xi' e_1 + \eta' e_2 = \xi f(e_1) + \eta f(e_2). \tag{2}$$

Mặt khác ta có thể đặt:
$$\begin{aligned}
f(e_1) &= \alpha_1 e_1 + \beta_1 e_2 \\
f(e_2) &= \alpha_2 e_1 + \beta_2 e_2.
\end{aligned} \tag{3}$$

Thay vào $(2)$ sẽ được:
$$\xi' e_1 + \eta' e_2 = (\alpha_1\xi + \alpha_2\eta)e_1 + (\beta_1\xi + \beta_2\eta)e_2 \implies \begin{cases} \xi' = \alpha_1\xi + \alpha_2\eta \\ \eta' = \beta_1\xi + \beta_2\eta. \end{cases} \tag{4}$$

Hệ phương trình $(4)$ biểu diễn bằng tọa độ phép biến $f(x)$. Đó là một hệ *phương trình tuyến tính*.

Định thức
$$\det f = \begin{vmatrix} \alpha_1 & \alpha_2 \\ \beta_1 & \beta_2 \end{vmatrix} = \alpha_1\beta_2 - \alpha_2\beta_1$$
gọi là *Định thức của phép tuyến tính $f$*.

Muốn thấy ý nghĩa hình học của định thức $\det f$, ta hãy tính *tích ngoài* (bạn đọc xem lại bài viết về tích ngoài của tác giả trong TH và TT số 2, 6/1985):
$$[f(e_1), f(e_2)] = [\alpha_1 e_1 + \beta_1 e_2,\; \alpha_2 e_1 + \beta_2 e_2] = (\alpha_1\beta_2 - \alpha_2\beta_1)[e_1, e_2]$$
$$\implies \frac{[f(e_1), f(e_2)]}{[e_1, e_2]} = \det f. \tag{5}$$

Cho một cặp vectơ bất kì (không đồng phương) $u, v$. Đặt $u = \lambda_1 e_1 + \lambda_2 e_2$, $v = \mu_1 e_1 + \mu_2 e_2$, ta có:
$$[u, v] = [\lambda_1 e_1 + \lambda_2 e_2,\; \mu_1 e_1 + \mu_2 e_2] \implies [u, v] = (\lambda_1\mu_2 - \lambda_2\mu_1)[e_1, e_2], \tag{6}$$
và:
$$[f(u), f(v)] = [\lambda_1 f(e_1) + \lambda_2 f(e_2),\; \mu_1 f(e_1) + \mu_2 f(e_2)] \implies [f(u), f(v)] = (\lambda_1\mu_2 - \lambda_2\mu_1)[f(e_1), f(e_2)]. \tag{7}$$

So sánh $(6)$ và $(7)$ ta được:
$$\frac{[f(u), f(v)]}{[u, v]} = \frac{[f(e_1), f(e_2)]}{[e_1, e_2]} = \det f. \tag{8}$$

Thế là với mọi cặp vectơ $u, v$ thì ta có:
$$\frac{[f(u), f(v)]}{[u, v]} = \text{const} = \det f.$$

Đó chính là ý nghĩa hình học (bất biến) của $\det f$: *qua phép biến tuyến tính $f$, tích ngoài của mọi cặp vectơ đều bị nhân với một hệ số như nhau và hệ số đó là $\det f$*. Như vậy, tích ngoài của hai vectơ là một *bất biến tương đối* của phép biến tuyến tính.

## II. Phép biến afin trong mặt phẳng

Cho điểm cố định $O$, một điểm bất kì $M$ được biểu diễn bằng vectơ – điểm $x = \overrightarrow{OM}$.

Nếu một phép biến nào đó biến điểm $M$ thành điểm $M'$ biểu diễn bởi $x' = \overrightarrow{OM'}$, sao cho:
$$x' = f(x) \tag{9}$$
mà $f$ là một phép biến tuyến tính, thì ta nói rằng phép biến ấy là một *phép biến afin tâm*. Rõ ràng là trong phép này, điểm $O$ không đổi và được gọi là *tâm* của phép afin tâm.

Còn nếu phép biến afin tâm được kèm theo một phép tịnh tiến $u$, tức là ta có phép:
$$x' = f(x) + u, \tag{10}$$
thì phép biến này được gọi là *phép biến afin*. Giả sử $A, B, C, D$ biến thành $A', B', C', D'$, tức là các vectơ $\overrightarrow{AB}, \overrightarrow{CD}$ lần lượt biến thành $\overrightarrow{A'B'}, \overrightarrow{C'D'}$. Ta hãy tính tỉ số $\dfrac{[\overrightarrow{A'B'}, \overrightarrow{C'D'}]}{[\overrightarrow{AB}, \overrightarrow{CD}]}$.

Gọi $a, b, c, d$ lần lượt là các vectơ $\overrightarrow{OA}, \overrightarrow{OB}, \overrightarrow{OC}, \overrightarrow{OD}$; $a', b', c', d'$ lần lượt là các vectơ $\overrightarrow{OA'}, \overrightarrow{OB'}, \overrightarrow{OC'}, \overrightarrow{OD'}$. Ta có $a' = f(a) + u$, $b' = f(b) + u$, $c' = f(c) + u$, $d' = f(d) + u$, suy ra:
$$\begin{cases}
\overrightarrow{A'B'} = f(b) - f(a) = f(b - a) = f(\overrightarrow{AB}) \\
\overrightarrow{C'D'} = f(d) - f(c) = f(d - c) = f(\overrightarrow{CD}).
\end{cases}$$

Vậy:
$$\frac{[\overrightarrow{A'B'}, \overrightarrow{C'D'}]}{[\overrightarrow{AB}, \overrightarrow{CD}]} = \frac{[f(\overrightarrow{AB}), f(\overrightarrow{CD})]}{[\overrightarrow{AB}, \overrightarrow{CD}]} = \det f.$$

Thế là trong phép biến afin, tích ngoài của mỗi cặp vectơ đều được nhân bởi một hệ số chung là $\det f$. $\det f$ cũng được gọi là *định thức của phép biến afin*. Ta giả thiết $\det f \ne 0$. Khi $\det f = 1$, tích ngoài là *một bất biến afin*. Nói chung, nó chỉ là một *bất biến tương đối*.

Phương trình của phép biến afin $(10)$ nếu viết theo tọa độ sẽ cho ta hệ phương trình bậc nhất:
$$\begin{cases}
\xi' = \alpha_1\xi + \beta_1\eta + \gamma_1 \\
\eta' = \alpha_2\xi + \beta_2\eta + \gamma_2
\end{cases} \tag{11}$$
trong đó $\xi, \eta$ là tọa độ của $x$; $\xi', \eta'$ là tọa độ của $x'$; còn $\gamma_1, \gamma_2$ là tọa độ của $u$. Phép biến afin có các tính chất sau đây:

1. Biến đường thẳng thành đường thẳng.
2. Bảo toàn tính song song của đường thẳng.
3. Bảo toàn tỉ số đơn của $3$ điểm thẳng hàng.
4. Nhân với một hệ số chung ($\det f$) tích ngoài của mọi cặp vectơ.

Bạn đọc có thể dễ dàng chứng minh các tính chất trên.

## III. Diện tích afin

Theo trực giác, ta hiểu diện tích là số đo một phần nào đó của mặt phẳng giới hạn trong một chu vi khép kín, số đo đó nói lên sự rộng lớn mức độ nào của phần mặt phẳng ấy. Nó có tính chất đương nhiên là *cộng tính*, nghĩa là nếu một hình $H$ gồm $2$ phần kề nhau $H_1$ và $H_2$ thì diện tích của $H$ bằng tổng diện tích của $H_1$ và $H_2$. Ta sẽ viết:
$$\overline{H} = \overline{H_1} + \overline{H_2}.$$
Ta dùng *gạch ngang ở trên* để chỉ diện tích.

Trong mặt phẳng afin, ta hãy công nhận hai tính chất sau đây:

1. Diện tích không đổi qua một phép tịnh tiến. Chẳng hạn, nếu $\overrightarrow{AA'} = \overrightarrow{BB'} = \overrightarrow{CC'}$, thì $\overline{ABC} = \overline{A'B'C'}$.
2. Diện tích không đổi qua phép đối xứng tâm. Chẳng hạn, nếu $\overrightarrow{OA'} = -\overrightarrow{OA}$, $\overrightarrow{OB'} = -\overrightarrow{OB}$, $\overrightarrow{OC'} = -\overrightarrow{OC}$, thì $\overline{ABC} = \overline{A'B'C'}$.

Bây giờ ta định nghĩa:

*Diện tích của hình bình hành là giá trị tuyệt đối của tích ngoài hai vectơ cạnh của nó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/232/figures/fig-11-dien-tich-afin-hbh.svg' | relative_url }}" alt="Hình bình hành ABCD với hai vectơ cạnh u và v">
  <figcaption>Hình bình hành ABCD với hai vectơ cạnh u, v</figcaption>
</figure>

Giả sử cho hình bình hành $ABCD$ với $\overrightarrow{AB} = \overrightarrow{DC} = u$, $\overrightarrow{BC} = \overrightarrow{AD} = v$, thì diện tích của nó là:
$$\sigma = \overline{ABCD} = |[u, v]|. \tag{12}$$

Dễ dàng thấy rằng việc chọn hướng và thứ tự của các vectơ cạnh là tùy ý, bởi vì việc ấy chỉ ảnh hưởng đến dấu của tích ngoài mà thôi.

**Hệ quả.** *Diện tích của một tam giác bằng $\dfrac{1}{2}$ tích ngoài của hai vectơ cạnh bất kì.*

Quả vậy, tam giác $ABC$ và tam giác $CDA$ có cùng diện tích vì đối xứng tâm với nhau. Vậy diện tích của mỗi tam giác ấy bằng $\dfrac{1}{2}$ diện tích của hình bình hành, tức:
$$\overline{ABC} = \overline{CDA} = \frac{1}{2}|[u, v]|.$$

Ta hãy đặt $\overrightarrow{CA} = w$. Ta thấy $u + v + w = 0$. Lấy tích ngoài lần lượt với $u, v$ thì:
$$[v, u] + [w, u] = 0, \qquad [u, v] + [w, v] = 0 \implies [u, v] = [v, w] = [w, u].$$

Thế là:
$$\overline{ABC} = \frac{1}{2}|[u, v]| = \frac{1}{2}|[v, w]| = \frac{1}{2}|[w, u]|. \tag{13}$$

**Chú ý.** Muốn tính diện tích của một hình đa giác, ta chia nó thành tam giác và bình hành rồi tính từng phần mà cộng lại. Nếu muốn tính diện tích của một hình có chu vi là đường cong, ta dùng phép tính tích phân.

Để kết luận bài này, ta có thể nói rằng trong hình học afin của mặt phẳng, ta đã có được một bất biến để thay thế vai trò của khoảng cách trong hình học phổ thông. Bất biến đó là diện tích của một hình bình hành (hoặc của một tam giác) mà biểu diễn bằng số là tích ngoài của hai vectơ (lấy giá trị tuyệt đối). Mọi phép biến afin đều chỉ nhân nó với cùng một hệ số là $\det f$. Như vậy, tỉ số của hai diện tích, sự bằng nhau của hai diện tích, đều có ý nghĩa bất biến trong hình học afin.
