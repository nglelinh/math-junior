---
layout: thtt_article
title: "Tích ngoài của hai vectơ trong mặt phẳng"
slug: "01-tich-ngoai-cua-hai-vecto-trong-mat-phang"
section: "Nói chuyện với bạn trẻ yêu toán"
author: "Nguyễn Thúc Hào"
issue: 142
month: "3–4"
year: 1985
magazine_pages: "2–4"
lang: vi
permalink: /thtt/142/01-tich-ngoai-cua-hai-vecto-trong-mat-phang/
---

**1.** Trong nhiều số của báo *Toán học và Tuổi trẻ*, các bạn đọc đã được giới thiệu về tích vô hướng của hai vectơ. Đó là một hàm số thực của hai vectơ, tuyến tính và đối xứng, còn gọi là một dạng song tuyến tính đối xứng. Cụ thể là với hai vectơ tùy ý $\vec{x}, \vec{y}$, người ta cho tương ứng một số thực, ký hiệu là $(\vec{x}, \vec{y})$ và được gọi là *tích vô hướng*, với các tính chất sau đây, được thỏa mãn với mọi vectơ $\vec{x}, \vec{y}, \vec{z}$ và mọi số thực $\alpha$:

$$\left.\begin{aligned}
(\vec{x}, \vec{y} + \vec{z}) &= (\vec{x}, \vec{y}) + (\vec{x}, \vec{z}) \\
(\vec{x} + \vec{z}, \vec{y}) &= (\vec{x}, \vec{y}) + (\vec{z}, \vec{y}) \\
(\alpha \vec{x}, \vec{y}) &= (\vec{x}, \alpha \vec{y}) = \alpha (\vec{x}, \vec{y})
\end{aligned}\right\} \tag{1}$$

$$(\vec{x}, \vec{y}) = (\vec{y}, \vec{x}) \tag{2}$$

$$\vec{x}^2 = (\vec{x}, \vec{x}) > 0, \quad \forall\, \vec{x} \ne \vec{0} \tag{3}$$

Với tích vô hướng và với giả thiết $(3)$, người ta định nghĩa độ dài, góc và xây dựng hình học Ơclit hoàn toàn chỉ bằng phép toán đại số vectơ.

**2.** Về phương diện thuần túy đại số, thì một dạng song tuyến đối xứng được xác định nếu ta cho trước giá trị của nó với hai vectơ khác không và không đồng phương $\vec{u}, \vec{v}$. Cụ thể là nếu ta cho trước các giá trị:

$$\vec{u}^2 = (\vec{u}, \vec{u}) = a > 0, \quad (\vec{u}, \vec{v}) = (\vec{v}, \vec{u}) = b, \quad \vec{v}^2 = (\vec{v}, \vec{v}) = c > 0.$$

Quả vậy, mọi cặp vectơ khác $\vec{x}, \vec{y}$ có thể phân tích theo $\vec{u}, \vec{v}$:

$$\vec{x} = x_1 \vec{u} + x_2 \vec{v}, \qquad \vec{y} = y_1 \vec{u} + y_2 \vec{v}$$

và khi đó:

$$\begin{aligned}
(\vec{x}, \vec{y}) &= (x_1 \vec{u} + x_2 \vec{v},\; y_1 \vec{u} + y_2 \vec{v}) \\
&= x_1 y_1 (\vec{u}, \vec{u}) + (x_1 y_2 + x_2 y_1)(\vec{u}, \vec{v}) + x_2 y_2 (\vec{v}, \vec{v})
\end{aligned}$$

tức:

$$(\vec{x}, \vec{y}) = x_1 y_1 a + (x_1 y_2 + x_2 y_1) b + x_2 y_2 c. \tag{4}$$

Như vậy là muốn xác định tích vô hướng, phải cho $3$ số thực là $a > 0$, $c > 0$ và $b$.

Do điều kiện $(3)$ và biểu thức sau đây suy ra từ $(4)$:

$$\vec{x}^2 = (\vec{x}, \vec{x}) = a x_1^2 + 2 b x_1 x_2 + c x_2^2 > 0. \tag{5}$$

Cho nên ta phải có điều kiện

$$ac - b^2 > 0. \tag{6}$$

**3.** Để có được ý nghĩa hình học của tích vô hướng, ta hãy quy ước rằng nếu $\vec{u}, \vec{v}$ là hai vectơ đơn vị (tức $|\vec{u}| = |\vec{v}| = 1$) và *vuông góc với nhau* thì:

$$\vec{u}^2 = (\vec{u}, \vec{u}) = 1, \quad (\vec{u}, \vec{v}) = 0, \quad \vec{v}^2 = (\vec{v}, \vec{v}) = 1.$$

Để chứng minh rằng quy ước như trên có hiệu lực với mọi cặp vectơ đơn vị vuông góc, ta hãy lấy thêm cặp $\vec{u}', \vec{v}'$ đơn vị và vuông góc với nhau. Ta dễ dàng thấy rằng (hình 1):

$$\left.\begin{aligned}
\vec{u}' &= \cos\alpha \cdot \vec{u} + \sin\alpha \cdot \vec{v} \\
\vec{v}' &= -\sin\alpha \cdot \vec{u} + \cos\alpha \cdot \vec{v}
\end{aligned}\right\} \tag{7}$$

trong đó $\alpha$ là góc của hai vectơ $\vec{u}, \vec{u}'$. Ta tính dễ dàng và thấy rằng nếu $\vec{u}^2 = 1$, $\vec{v}^2 = 1$, $(\vec{u}, \vec{v}) = 0$, thì ta cũng có:

$$\vec{u}'^2 = 1, \quad \vec{v}'^2 = 1, \quad (\vec{u}', \vec{v}') = 0.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Cặp vectơ đơn vị vuông góc u, v và cặp quay u', v' góc α">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Biểu diễn hai vectơ x, y theo cặp vectơ đơn vị trực chuẩn u, v">
  <figcaption>Hình 2</figcaption>
</figure>

Bây giờ ta hãy lấy hai vectơ tùy ý $\vec{x}, \vec{y}$. Ta chọn vectơ đơn vị $\vec{u}$ cùng hướng với $\vec{x}$, còn vectơ đơn vị $\vec{v}$ thì vuông góc với $\vec{u}$, sao cho góc của hai vectơ $\vec{u}, \vec{v}$ bằng $+\pi/2$.

Ta có:

$$\begin{aligned}
\vec{x} &= |\vec{x}| \cdot \vec{u} \\
\vec{y} &= |\vec{y}|\cos\alpha \cdot \vec{u} + |\vec{y}|\sin\alpha \cdot \vec{v}
\end{aligned}$$

Do đó

$$(\vec{x}, \vec{y}) = |\vec{x}| \cdot |\vec{y}| \cos\alpha.$$

Đẳng thức trên cho ta ý nghĩa hình học của tích vô hướng. Và cũng chính đẳng thức ấy, ngược lại, có thể lấy làm định nghĩa cho góc hình học $\alpha$ của hai vectơ (tức của hai tia).

Cũng theo $(7)$, điều kiện cần và đủ cho hai vectơ khác không $\vec{x}, \vec{y}$ vuông góc với nhau là:

$$(\vec{x}, \vec{y}) = 0.$$

**4.** Bây giờ xin giới thiệu với bạn đọc một hàm số tuyến tính khác của $2$ vectơ tùy ý, không đối xứng như tích vô hướng, mà lại là *phản xứng*, tức là giá trị của nó đổi dấu (không đổi giá trị tuyệt đối) khi ta hoán vị hai vectơ. Hàm số này được gọi là *một dạng ngoài của hai vectơ*. Ta sẽ gọi nó là *tích ngoài* của hai vectơ, ký hiệu $[\vec{x}, \vec{y}]$, với $\vec{x}, \vec{y}$ là những vectơ tùy ý. Với mọi vectơ $\vec{x}, \vec{y}, \vec{z}$ và với mọi số thực $\alpha$, ta sẽ có như với tích vô hướng:

$$\left.\begin{aligned}
[\vec{x}, \vec{y} + \vec{z}] &= [\vec{x}, \vec{y}] + [\vec{x}, \vec{z}] \\
[\vec{x} + \vec{z}, \vec{y}] &= [\vec{x}, \vec{y}] + [\vec{z}, \vec{y}] \\
[\alpha \vec{x}, \vec{y}] &= [\vec{x}, \alpha \vec{y}] = \alpha [\vec{x}, \vec{y}]
\end{aligned}\right\} \tag{9}$$

Nhưng, khác với tích vô hướng:

$$[\vec{x}, \vec{y}] = -[\vec{y}, \vec{x}] \tag{10}$$

và tất nhiên là

$$[\vec{x}, \vec{x}] = 0. \tag{11}$$

Tích ngoài, định nghĩa như trên, còn gọi là *tích lệch*, hoặc *tích thay dấu*.

**5.** Cũng như với tích vô hướng, ta hãy chọn hai vectơ $\vec{u}, \vec{v}$ nào đó, khác không và không đồng phương. Tất nhiên:

$$[\vec{u}, \vec{u}] = 0, \qquad [\vec{v}, \vec{v}] = 0.$$

Còn $[\vec{u}, \vec{v}]$, ta đặt

$$[\vec{u}, \vec{v}] = \delta \ne 0.$$

$\delta$ là một số thực *khác không*, chọn tùy ý, ứng với cặp $\{\vec{u}, \vec{v}\}$. Khi đó, hàm $[\vec{x}, \vec{y}]$ là hoàn toàn xác định. Quả vậy, từ:

$$\vec{x} = x_1 \vec{u} + x_2 \vec{v}, \qquad \vec{y} = y_1 \vec{u} + y_2 \vec{v}$$

và $(9)$, $(10)$, $(11)$ ta suy ra:

$$\begin{aligned}
[\vec{x}, \vec{y}] &= [x_1 \vec{u} + x_2 \vec{v},\; y_1 \vec{u} + y_2 \vec{v}] \\
&= (x_1 y_2 - x_2 y_1) [\vec{u}, \vec{v}] \\
[\vec{x}, \vec{y}] &= (x_1 y_2 - x_2 y_1)\delta. \tag{12}
\end{aligned}$$

Thế là đối với tích ngoài của hai vectơ trong mặt phẳng, chỉ cần cho giá trị $\delta \ne 0$ của nó với hai vectơ chọn tùy ý, khác không và không đồng phương, là đủ để xác định nó.

Một tính chất cơ bản của tích ngoài là:

Điều kiện cần và đủ cho hai vectơ $\vec{x} \ne \vec{0}$, $\vec{y} \ne \vec{0}$ đồng phương với nhau là:

$$[\vec{x}, \vec{y}] = 0.$$

Mệnh đề trên suy ra dễ dàng từ $(12)$.

**6.** Bây giờ để có được ý nghĩa hình học, ta qui ước rằng $\delta = +1$ khi hai vectơ $\vec{u}, \vec{v}$ là đơn vị và tạo thành một góc vuông theo chiều thuận, tức góc của $\vec{u}$ và $\vec{v}$ bằng $+\pi/2$. Qui ước này có hiệu lực với mọi cặp vectơ như vậy.

Thực thế, mọi cặp vectơ $\vec{u}', \vec{v}'$ đơn vị và vuông góc thuận có thể phân tích theo cặp $\vec{u}, \vec{v}$ như đã làm ở trên $(7)$. Và ta thấy rằng

$$[\vec{u}, \vec{v}] = +1 \implies [\vec{u}', \vec{v}'] = +1.$$

Với hai vectơ bất kỳ $\vec{x}, \vec{y}$, ta chọn $\vec{u}$ cùng hướng với $\vec{x}$ (xem hình 2), thì ta có

$$\begin{aligned}
\vec{x} &= |\vec{x}| \vec{u} \\
\vec{y} &= |\vec{y}|\cos\alpha \cdot \vec{u} + |\vec{y}|\sin\alpha \cdot \vec{v}.
\end{aligned}$$

Vậy:

$$[\vec{x}, \vec{y}] = |\vec{x}| \cdot |\vec{y}| \sin\alpha.$$

Đó là ý nghĩa hình học của $[\vec{x}, \vec{y}]$. Nếu chỉ lấy giá trị tuyệt đối, thì $|[\vec{x}, \vec{y}]|$ bằng *diện tích* của hình bình hành vẽ với $2$ vectơ $\vec{x}, \vec{y}$ làm cạnh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/142/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Hình bình hành OACB có diện tích có hướng [x, y]">
  <figcaption>Hình 3</figcaption>
</figure>

Nếu ta quy ước rằng diện tích mang dấu $+$ nếu góc $\alpha = (\vec{x}, \vec{y}) > 0$ và mang dấu $-$ nếu $\alpha < 0$ thì khi đó $[\vec{x}, \vec{y}]$ là *diện tích có hướng* của hình bình hành.

**7.** Tóm lại, trong hình học phẳng, với hai vectơ tùy ý $\vec{x}, \vec{y}$, ta xác định tích vô hướng và tích ngoài là:

$$\left.\begin{aligned}
(\vec{x}, \vec{y}) &= |\vec{x}| \cdot |\vec{y}| \cos\alpha \\
[\vec{x}, \vec{y}] &= |\vec{x}| \cdot |\vec{y}| \sin\alpha
\end{aligned}\right\} \tag{14}$$

và từ hai biểu thức trên, ta suy ra:

$$(\vec{x}, \vec{y})^2 + [\vec{x}, \vec{y}]^2 = \vec{x}^2 \cdot \vec{y}^2. \tag{15}$$

Đẳng thức này cho thấy quan hệ giữa tích ngoài và tích vô hướng.

Hai tích vô hướng và tích ngoài đều có ứng dụng rộng rãi trong hình học vectơ phẳng. Nói chung, khi người ta chỉ xét đến những tính chất như điểm thẳng hàng, đường thẳng đồng qui, đường thẳng song song, đoạn thẳng chia theo tỷ lệ, tỷ số diện tích, tức là những tính chất gọi là *tính chất afin*, thì người ta chỉ cần dùng đến tích ngoài mà thôi. Còn khi người ta xét cả đến những tính chất có liên quan đến *độ dài và góc* thì người ta cần dùng đến tích vô hướng, mà đôi khi cũng nên dùng cả tích ngoài nữa.
