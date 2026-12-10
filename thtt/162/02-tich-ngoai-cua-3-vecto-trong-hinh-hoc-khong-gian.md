---
layout: thtt_article
title: "Tích ngoài của 3 véctơ trong hình học không gian"
slug: "02-tich-ngoai-cua-3-vecto-trong-hinh-hoc-khong-gian"
section: "Tìm hiểu sâu thêm"
author: "Nguyễn Thúc Hào"
issue: 162
month: "7–8"
year: 1988
magazine_pages: "2–4"
lang: vi
permalink: /thtt/162/02-tich-ngoai-cua-3-vecto-trong-hinh-hoc-khong-gian/
---

**1.** Trong một số bài viết trước (THTT số 2 và 6-1985, số 6-1986), tôi đã giới thiệu với bạn đọc tích ngoài của 2 véctơ trong mặt phẳng, như là một hàm số thực, tuyến tính và phản xứng của 2 véctơ. Giờ đây, tôi xin giới thiệu *tích ngoài của 3 véctơ* $x, y, z$ (ta quy ước bỏ dấu mũi tên) trong không gian. Đó là một hàm số thực của $x, y, z$, *tuyến tính* và *phản xứng*, ký hiệu là $[x, y, z]$. Nó là *tuyến tính đối với mỗi véctơ*, nghĩa là, đối với $x$ chẳng hạn, ta có:

$$\left.\begin{aligned}
[x_1 + x_2, y, z] &= [x_1, y, z] + [x_2, y, z] \\
[\alpha x, y, z] &= \alpha[x, y, z]
\end{aligned}\right\} \qquad (1)$$

với mọi véctơ $x, x_1, x_2, y, z$ và với mọi số thực $\alpha$.

Nó là phản xứng, nghĩa là nếu hoán vị hai véctơ nào đó cho nhau thì giá trị của tích ngoài đổi thành số đối xứng. Chẳng hạn, ta có:

$$[x, y, z] = -[y, x, z] \qquad (2)$$

hoặc

$$[x, y, z] = -[z, y, x]. \qquad (2')$$

Đặc biệt:

$$[x, x, z] = 0. \qquad (3)$$

Ta suy ra nếu trong $3$ véctơ $x, y, z$ có $2$ véctơ đồng phương thì tích ngoài của chúng bằng $0$. Chẳng hạn nếu $y = \alpha x$, thì:

$$[x, \alpha x, z] = \alpha[x, x, z] = 0. \qquad (4)$$

**2.** Cho $3$ véctơ $a, b, c$. Ta biểu diễn chúng bằng các đoạn thẳng định hướng có chung một gốc $O$:

$$\overrightarrow{OA} = a, \qquad \overrightarrow{OB} = b, \qquad \overrightarrow{OC} = c.$$

Nếu các đoạn ấy cùng thuộc một mặt phẳng thì các véctơ $a, b, c$ gọi là *đồng phẳng* hoặc *cộng diện*.

Bây giờ để xác định tích ngoài của $3$ véctơ bất kỳ, ta hãy chọn một bộ ba véctơ tùy ý, không đồng phẳng, $\{u, v, w\}$ và quy ước cho $[u, v, w]$ một giá trị $\delta \neq 0$ cho trước:

$$[u, v, w] = \delta \qquad (\delta \neq 0).$$

Khi đó, mọi bộ ba véctơ $\{x, y, z\}$ có thể phân tích theo $u, v, w$ như sau:

$$\left.\begin{aligned}
x &= x_1 u + x_2 v + x_3 w \\
y &= y_1 u + y_2 v + y_3 w \\
z &= z_1 u + z_2 v + z_3 w
\end{aligned}\right\} \qquad (5)$$

và ta sẽ có:

$$[x, y, z] = [x_1 u + x_2 v + x_3 w,\; y_1 u + y_2 v + y_3 w,\; z_1 u + z_2 v + z_3 w].$$

Ta khai triển vế thứ hai, dựa vào hai tính chất tuyến tính và phản xứng, cuối cùng sẽ được:

$$[x, y, z] = (x_1 y_2 z_3 + x_2 y_3 z_1 + x_3 y_1 z_2 - x_3 y_2 z_1 - x_2 y_1 z_3 - x_1 y_3 z_2) \times [u, v, w]. \qquad (6)$$

Đẳng thức này cho ta giá trị của $[x, y, z]$ từ giá trị $\delta$ của $[u, v, w]$. Ta quy ước viết gọn biểu thức trong ngoặc của vế bên phải của $(6)$ bằng cách đặt:

$$\begin{vmatrix} x_1 & x_2 & x_3 \\ y_1 & y_2 & y_3 \\ z_1 & z_2 & z_3 \end{vmatrix} = x_1 y_2 z_3 + x_2 y_3 z_1 + x_3 y_1 z_2 - x_3 y_2 z_1 - x_2 y_1 z_3 - x_1 y_3 z_2, \qquad (7)$$

tức dưới dạng một bảng số hình vuông, có $3$ hàng, $3$ cột, gọi là *định thức*. Như vậy, hệ thức $(6)$ viết gọn là:

$$[x, y, z] = \begin{vmatrix} x_1 & x_2 & x_3 \\ y_1 & y_2 & y_3 \\ z_1 & z_2 & z_3 \end{vmatrix} [u, v, w]. \qquad (8)$$

Giá trị của định thức, ta tính theo biểu thức trong vế thứ hai của đẳng thức $(7)$. Để nhớ cách tính, người ta đặt ra quy tắc sau (*quy tắc Sarrus*): Ta viết định thức như trong vế đầu của $(7)$ rồi viết hai cột nhất nhì vào làm cột thứ tư và thứ năm:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-02-sarrus.svg' | relative_url }}" alt="Sơ đồ quy tắc Sarrus tính định thức cấp 3">
  <figcaption>Sơ đồ quy tắc Sarrus</figcaption>
</figure>

Ta lập các tích số của $3$ phần tử theo các đường chấm chấm. Nếu từ trên đi xuống sang bên phải thì đặt dấu $+$ trước tích số, còn nếu từ trên đi xuống sang bên trái thì đặt dấu $-$ trước tích số.

Ta chú ý rằng định thức có thể viết dưới dạng:

$$\Delta = \begin{vmatrix} x_1 & x_2 & x_3 \\ y_1 & y_2 & y_3 \\ z_1 & z_2 & z_3 \end{vmatrix} = z_1(x_2 y_3 - x_3 y_2) + z_2(x_3 y_1 - x_1 y_3) + z_3(x_1 y_2 - x_2 y_1),$$

tức dưới dạng $\Delta = A z_1 + B z_2 + C z_3$.

Nếu chọn hai véctơ $x, y$ không đồng phương thì $A, B, C$ không triệt tiêu đồng thời và ta có thể chọn $z_1, z_2, z_3$ (bằng vô số cách), tức chọn véctơ $z$ sao cho $\Delta \neq 0$ và do đó

$$[x, y, z] \neq 0.$$

Thế là ta có vô số cách chọn $x, y, z$ để cho tích ngoài của chúng khác không.

**3. Điều kiện đồng phẳng cho $3$ véctơ (khác không).**

Ta sẽ chứng minh rằng $3$ véctơ khác không $x, y, z$ là đồng phẳng nếu và chỉ nếu tích ngoài của chúng bằng $0$:

$$[x, y, z] = 0. \qquad (9)$$

*a) Điều kiện cần:* Giả sử $x, y, z$ đồng phẳng. Khi đó ta có $z = \alpha x + \beta y$ và

$$[x, y, z] = [x, y, \alpha x + \beta y] = \alpha[x, y, x] + \beta[x, y, y] = 0.$$

*b) Điều kiện đủ:* Giả sử ta có $[x, y, z] = 0$.

Nếu $x, y$ đồng phương thì rõ ràng là chúng đồng phẳng với mọi véctơ $z$.

Nếu $x, y$ không đồng phương, ta chọn véctơ $t$ sao cho

$$[x, y, t] \neq 0.$$

Các véctơ $\{x, y, t\}$ sẽ không đồng phẳng (theo phần a) và ta có thể phân tích $z$ theo $x, y, t$:

$$z = \alpha x + \beta y + \gamma t$$

và

$$[x, y, z] = [x, y, \alpha x + \beta y + \gamma t] = \gamma[x, y, t].$$

Ta thấy rằng $[x, y, z] = 0$ kéo theo $\gamma = 0$, tức là $z$ đồng phẳng với $x, y$.

**4.** Bây giờ ta xác định giá trị cho tích ngoài trong *hình học Ơ-cơ-lit* với quy ước là $[x, y, z] = 1$ nếu $x, y, z$ là véctơ đơn vị và tạo thành một *tam diện thuận*. Khi đó bộ ba $\{x, y, z\}$ gọi là *một cơ sở trực chuẩn*.

Điều quan trọng cần nêu là quy ước trên chỉ có nghĩa, nếu một khi tích ngoài bằng $1$ với một cơ sở trực chuẩn nào đó rồi thì nó sẽ bằng $1$ với mọi cơ sở trực chuẩn khác. Ta phải chứng minh điều đó. Trước hết ta lấy một cơ sở trực chuẩn thứ hai là $\{x', y', z'\}$ có chung véctơ $z$ với cơ sở trực chuẩn $\{x, y, z\}$.

Ta phải chứng minh:

$$[x, y, z] = 1 \implies [x', y', z'] = 1.$$

Gọi $\alpha = \widehat{xOx'}$ (xem hình vẽ 1) ta sẽ có:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Hai cơ sở trực chuẩn chung trục z, góc quay alpha">
  <figcaption>Hình 1</figcaption>
</figure>

$$\begin{aligned}
x' &= x\cos\alpha + y\sin\alpha, \\
y' &= -x\sin\alpha + y\cos\alpha, \\
z' &= z
\end{aligned}$$

và

$$[x', y', z'] = \begin{vmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{vmatrix} = \cos^2\alpha + \sin^2\alpha = 1.$$

Trong trường hợp tổng quát, vị trí của $\{x', y', z'\}$ là bất kỳ so với vị trí của $\{x, y, z\}$. Ta gọi $OU$ là giao tuyến của mặt phẳng $(XOY)$ với mặt phẳng vuông góc với $OZ'$ qua $O$, tức là mặt phẳng chứa $OX', OY'$. Ta chọn trục $OV$ sao cho $\{u, v, z'\}$ là trực chuẩn và trục $OR$ sao cho $\{u, r, z\}$ là trực chuẩn (xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Các góc Euler psi, theta, phi">
  <figcaption>Hình 2</figcaption>
</figure>

Ta lần lượt biến đổi cơ sở $\{x, y, z\}$ theo $3$ bước:

1. $\{x, y, z\} \to \{u, r, z\}$ với phép quay trục $Z$, góc $\psi$.
2. $\{u, r, z\} \to \{u, v, z'\}$ với phép quay trục $U$, góc $\theta$.
3. $\{u, v, z'\} \to \{x', y', z'\}$ với phép quay trục $Z'$, góc $\varphi$.

Trong mỗi bước, cơ sở sau có chung một trục với cơ sở trước, cho nên nếu tích ngoài của cơ sở trước bằng một thì tích ngoài của cơ sở sau cũng bằng $1$:

$$[x', y', z'] = [u, v, z'] = [u, r, z] = [x, y, z] = 1.$$

Các góc $\psi, \theta, \varphi$ gọi là các góc Euler (Động học).

**5. Thể tích hình hộp:**

Cho $3$ véctơ bất kỳ, không đồng phẳng, $x, y, z$, mà ta biểu diễn bằng các đoạn $OA, OB, OC$:

$$x = \overrightarrow{OA}, \qquad y = \overrightarrow{OB}, \qquad z = \overrightarrow{OC}.$$

Hình hộp vẽ trên $3$ cạnh $OA, OB, OC$ cũng sẽ gọi là hình hộp vẽ trên $3$ véctơ $x, y, z$. Ta chọn một cơ sở trực chuẩn $\{u, v, w\}$ sao cho $u$ cùng phương với $x$, và $v$ đồng phẳng với $x, y$.

Như vậy, ta có thể viết (xem hình 3):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/162/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3: Phân tích 3 vectơ x, y, z trong cơ sở trực chuẩn u, v, w">
  <figcaption>Hình 3</figcaption>
</figure>

$$\begin{aligned}
x &= |x| \cdot u, \\
y &= |y|\cos\alpha \cdot u + |y|\sin\alpha \cdot v,
\end{aligned}$$

trong đó ta gọi $\alpha$ là góc $\widehat{xOy}$.

Mặt khác, ta phân tích $z$:

$$z = k + h,$$

trong đó $k$ đồng phẳng với $x, y$ và $v$, còn $h$ theo phương $w$ (vuông góc với mặt phẳng $(u, v)$).

Khi đó:

$$[x, y, z] = [x, y, k + h] = [x, y, h]$$

vì ta có $[x, y, k] = 0$.

Vậy

$$\begin{aligned}
[x, y, z] &= [x, y, h] \\
&= [|x|u,\; |y|\cos\alpha \cdot u + |y|\sin\alpha \cdot v,\; h] \\
&= |x| \cdot |y|\sin\alpha \cdot [u, v, h],
\end{aligned}$$

nhưng $h = \pm |h| w$, cho nên

$$[x, y, z] = \pm |x| \cdot |y|\sin\alpha \cdot |h| \cdot [u, v, w] = \pm |x| \cdot |y|\sin\alpha \cdot |h|.$$

Ta thấy $|x| \cdot |y|\sin\alpha = S$, nếu gọi $S$ là diện tích hình bình hành vẽ trên $x, y$. Còn $|h|$ là chiều cao của hình hộp mà đáy là hình bình hành ấy và đáy trên có một đỉnh là $C$ ($z = \overrightarrow{OC}$). Thế là:

$$[x, y, z] = \pm |h| \cdot S = \pm V. \qquad (10)$$

$V$ là thể tích hình hộp có cạnh $OA, OB, OC$.

Nếu $h$ cùng hướng với $w$, tức tam diện $\{\overrightarrow{OA}, \overrightarrow{OB}, \overrightarrow{OC}\}$ là thuận thì ta có

$$[x, y, z] = V.$$

Như vậy, thể tích hình hộp có cạnh $\overrightarrow{OA} = x$, $\overrightarrow{OB} = y$, $\overrightarrow{OC} = z$ bằng $[x, y, z]$ nếu tam diện $\{x, y, z\}$ là thuận. Nếu tam diện ấy là nghịch, ta có tích ngoài âm, nên phải lấy giá trị tuyệt đối.

Tóm lại, tích ngoài $[x, y, z]$ là thể tích của hình hộp vẽ trên $3$ véctơ $x, y, z$ với dấu $+$ nếu $\{x, y, z\}$ là một tam diện thuận, với dấu $-$ nếu ngược lại. Đó là ý nghĩa hình học của tích ngoài của $3$ véctơ. Theo ý nghĩa đó, rõ ràng là tích ngoài $[x, y, z]$ bằng $0$ khi và chỉ khi $3$ véctơ $x, y, z$ đồng phẳng.
