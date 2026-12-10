---
layout: thtt_article
title: "Tầm quan trọng của một cách nhìn (Tiếp theo kỳ trước)"
slug: "01-tam-quan-trong-cua-mot-cach-nhin"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 103
month: "7-8"
year: 1978
magazine_pages: "1–3"
lang: vi
permalink: /thtt/103/01-tam-quan-trong-cua-mot-cach-nhin/
---

*(Tiếp theo kỳ trước)*

Kỳ trước, chúng ta đã thấy rằng chỉ cần đổi cách nhìn về các số thực là ta đã thấy cả một chân trời rộng mở với khá nhiều điều kỳ lạ. Để thấm thía hơn sức mạnh của cách suy nghĩ đã trình bày lần trước, cần thấy rõ hơn lợi ích to lớn và thiết thực của những điều kỳ lạ đó.

## Các số phức

Ta hãy xét các lệnh dạng $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$. Một lệnh dạng đó có thể viết như sau:

$$\begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix} + b \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = a + bi.$$

Đứng ở góc độ «số» thì ta gọi $a + bi$ là một *số phức* ($a, b$ là số thực, $i = \sqrt{-1}$). Căn cứ vào định nghĩa tổng và tích các lệnh đã gặp ở kỳ trước, ta có ngay:

$$(a + bi) + (a' + b'i) = (a + a') + (b + b')i,$$

$$(a + bi)(c + di) = (ac - bd) + (ad + bc)i,$$

và từ đó suy ra rằng đối với các số phức, ta có thể làm các phép cộng, trừ, nhân, chia một cách dễ dàng y như khi ta làm các phép đó đối với các số thực.

Hai số phức $a + bi$ và $a - bi$ được gọi là hai *số phức liên hợp*. Tổng và tích của hai số phức liên hợp lại là những số thực:

$$(a + bi) + (a - bi) = 2a, \tag{1}$$

$$(a + bi)(a - bi) = a^2 + b^2. \tag{2}$$

Khi tính toán với các số thực, ta có thể gặp phải «chướng ngại vật» sau đây: lấy căn bậc hai các số âm. Với các số phức, ta không gặp chướng ngại vật đó. Đó là ưu thế của các số phức. Từ các số phức có khi ta có thể trở về các số thực nhờ các đẳng thức $(1)$ và $(2)$ vừa nêu. Vì vậy, số phức xuất hiện trong các tính toán nhiều khi như một chiếc cầu giúp ta qua sông (vượt chướng ngại vật) đỡ phải đi đường vòng rất xa. Cũng có thể đôi khi ví số phức như những ông bụt trong chuyện thần thoại, xuất hiện một lúc để giúp đỡ người lương thiện xong lại biến mất. Bí hiểm và nên thơ nhưng lại rất dễ hiểu với thực chất là «lệnh» của các số phức.

Để minh họa điều này, ta hãy lấy ví dụ sau đây: Chúng ta đều biết rằng, khi xét trục đẳng phương của hai vòng tròn, ta phải xét ba trường hợp hai vòng tròn cắt nhau, tiếp nhau và không cắt nhau. Đơn giản nhất là trường hợp hai vòng tròn cắt nhau: lúc đó trục đẳng phương là đường thẳng nối hai giao điểm. Đôi khi có học sinh làm toán về trục đẳng phương ước rằng giá hai vòng tròn nào cũng cắt nhau cả thì sung sướng quá, đỡ rắc rối biết bao nhiêu. Có thể nói rằng với các số phức thì ước mơ đó đã thành sự thật.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/103/figures/fig-cach-nhin-h3.svg' | relative_url }}" alt="Hình 3: Hai vòng tròn tâm O(0,0) bán kính 1, O'(4,0) bán kính 2 và trục đẳng phương D">
  <figcaption>Hình 3</figcaption>
</figure>

Nếu ta dùng tọa độ như ở hình 3 thì với hai vòng tròn tâm $O, O'$ có bán kính theo thứ tự bằng $1$ và $2$ ta sẽ có hai phương trình của chúng theo thứ tự là:

$$x^2 + y^2 = 1, \tag{3}$$

$$(x - 4)^2 + y^2 = 4. \tag{4}$$

Giải hệ phương trình $(3)$ và $(4)$ để tìm giao điểm của hai vòng tròn thì sẽ đụng phải chướng ngại vật là căn bậc hai của một số âm:

$$x = \frac{13}{8}, \qquad y = \pm\frac{\sqrt{-105}}{8}.$$

Nhưng nếu ta xem $x, y$ trong $(3)$ và $(4)$ như là những lệnh cho bởi những ma trận dạng $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ thì hệ phương trình $(3)$ và $(4)$ có hai nghiệm:

$$x = \begin{pmatrix} \dfrac{13}{8} & 0 \\ 0 & \dfrac{13}{8} \end{pmatrix}, \qquad y = \begin{pmatrix} 0 & -\dfrac{\sqrt{105}}{8} \\ \dfrac{\sqrt{105}}{8} & 0 \end{pmatrix}$$

và

$$x = \begin{pmatrix} \dfrac{13}{8} & 0 \\ 0 & \dfrac{13}{8} \end{pmatrix}, \qquad y = \begin{pmatrix} 0 & \dfrac{\sqrt{105}}{8} \\ -\dfrac{\sqrt{105}}{8} & 0 \end{pmatrix}.$$

Thực chất là đem lệnh $\begin{pmatrix} \dfrac{13}{8} & 0 \\ 0 & \dfrac{13}{8} \end{pmatrix}$ và một trong hai lệnh $\begin{pmatrix} 0 & \mp\dfrac{\sqrt{105}}{8} \\ \pm\dfrac{\sqrt{105}}{8} & 0 \end{pmatrix}$ thi hành liên tiếp mỗi lệnh hai lần trên bất cứ véctơ nào thì cũng được hai véctơ có tổng bằng véctơ đã cho ($x^2\vec{V} + y^2\vec{V} = 1\cdot\vec{V}$); còn đem thi hành lệnh $\begin{pmatrix} \dfrac{13}{8} - 4 & 0 \\ 0 & \dfrac{13}{8} - 4 \end{pmatrix}$ và một trong hai lệnh $\begin{pmatrix} 0 & \mp\dfrac{\sqrt{105}}{8} \\ \pm\dfrac{\sqrt{105}}{8} & 0 \end{pmatrix}$ cũng liên tiếp mỗi lệnh hai lần trên bất cứ véctơ nào thì cũng được hai véctơ có tổng bằng véctơ đã cho kéo dài ra gấp $4$ lần về phía mút của véctơ ($(x - 4)^2\vec{V} + y^2\vec{V} = 4\vec{V}$).

Để cho sự phân biệt trong tư duy được sâu sắc, ta sẽ gọi tập hợp tất cả các điểm của một vòng tròn vẽ ra trên giấy là một *vòng hình*, còn tập hợp tất cả các nghiệm của phương trình vòng tròn đó là một *vòng số* hay một *vòng lệnh* tùy theo ta xem $x$ và $y$ ở trong phương trình là những số hay những lệnh. Tùy theo ta xem các số đó là thực hay phức mà ta sẽ gọi là *vòng số thực*, *vòng lệnh thực* hay *vòng số phức*, *vòng lệnh phức*. Vì mỗi số thực $a$ cũng là một số phức đặc biệt $a + bi$ với $b = 0$ nên mỗi vòng lệnh phức chứa toàn bộ vòng lệnh thực tương ứng. Xem hai vòng hình $O, O'$ (hình 3) ta thấy ngay rằng đường thẳng $D$ cắt vuông góc trục $Ox$ tại điểm có hoành độ $\dfrac{13}{8}$ chính là trục đẳng phương của hai vòng. Hai vòng hình đó ứng với hai vòng lệnh phức cắt nhau ở hai «điểm» đều có «hoành độ» (ta mở rộng phạm vi sử dụng hai danh từ «điểm» và «hoành độ») là lệnh $\dfrac{13}{8}$.

Mỗi điểm của một vòng hình ứng với một «điểm» của vòng lệnh thực tương ứng và ngược lại mỗi điểm của vòng lệnh thực này ứng với một điểm của vòng hình tương ứng. Nếu ta xét vòng lệnh phức thì không có sự tương ứng một đối một như vậy vì có những «điểm» của vòng lệnh phức chẳng ứng với điểm nào cả của vòng hình tương ứng. Để cho có sự tương ứng một đối một đó, ta tưởng tượng rằng mặt phẳng chứa vòng hình được bổ sung thêm những điểm mới. Những điểm này có hoành độ hoặc tung độ hoặc cả hai là những số phức dạng $a + bi$ trong đó $b \neq 0$. Những điểm như vậy gọi là những điểm «ảo» của mặt phẳng chứa vòng hình. Ứng với hai giao điểm nói trên của hai vòng lệnh phức $(3)$ và $(4)$ ta có hai giao điểm ảo của hai vòng hình tương ứng. Vì hai giao điểm của hai vòng lệnh phức đều có «hoành độ» là lệnh $13/8$ nên ta có cơ sở để nói rằng hai giao điểm ảo tương ứng cũng có hoành độ $x = 13/8$, nghĩa là hai giao điểm đó cũng nằm trên trục đẳng phương. Vậy, với các điểm ảo mà bản chất không có gì bí mật đứng ở góc độ «lệnh», ta có thể nói rằng trong bất cứ trường hợp nào, trục đẳng phương cũng đi qua hai giao điểm (thực, ảo hay trùng nhau) của hai vòng tròn. Ta đã vượt qua được «chướng ngại vật».

## Các số đôi

Ta hãy xét các lệnh dạng

$$\begin{pmatrix} a & b \\ b & a \end{pmatrix} = \begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix} + b \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = a + be.$$

Đứng ở góc độ «số» thì ta gọi $a + be$ là một *số đôi* ($a, b$ là số thực, $e^2 = 1$ nhưng $e \neq \pm 1$).

Cũng có thể tính toán trên các số đôi giống như trên các số phức nhưng phải thận trọng hơn vì ở đây có nhiều điều kỳ lạ hơn:

Ta đặt

$$e_+ = \frac{1 + e}{2}, \qquad e_- = \frac{1 - e}{2}.$$

Bạn đọc dễ nhận ra rằng $e_+$ chính là lệnh: «chiếu vuông góc véctơ đã cho xuống phân giác thứ nhất», còn $e_-$ là lệnh: «chiếu vuông góc xuống phân giác thứ hai».

Ta có:

$$e_+^2 = \frac{1 + e^2 + 2e}{4} = \frac{2 + 2e}{4} = \frac{1 + e}{2} = e_+, \tag{5}$$

$$e_-^2 = \frac{1 + e^2 - 2e}{4} = \frac{2 - 2e}{4} = \frac{1 - e}{2} = e_-. \tag{6}$$

Vậy $e_+$ và $e_-$ đều có tính chất *lũy đẳng*.

$$e_+ e_- = \frac{1 + e}{2} \cdot \frac{1 - e}{2} = 0. \tag{7}$$

Vậy $e_+$ và $e_-$ là những *ước của $0$*. Đó là một điều kỳ lạ không có trong phạm vi các số thực và các số phức. Với các số đôi, nếu gặp một tích bằng $0$ chớ vội hấp tấp kết luận rằng ít nhất cũng phải có một thừa số bằng $0$. Vì $e = e_+ - e_-$ nên mọi số đôi $a + be$ đều có thể diễn tả theo $e_+$ và $e_-$, và do các tính chất $(5), (6), (7)$ của $e_+$ và $e_-$, ta thấy rằng các tính toán trên các số đôi đơn giản đi rất nhiều.

Mỗi phép cộng, trừ, nhân, chia, nâng lên lũy thừa đối với các số đôi tương đương với hai phép tương tự đối với các số thực. Cụ thể là:

$$(ae_+ + be_-) \pm (ce_+ + de_-) = (a \pm c)e_+ + (b \pm d)e_-, \tag{8}$$

$$(ae_+ + be_-)(ce_+ + de_-) = ace_+ + bde_-, \tag{9}$$

đặc biệt:

$$(ae_+ + be_-)^2 = a^2 e_+ + b^2 e_-, \tag{10}$$

do đó:

$$(ae_+ + be_-)^n = a^n e_+ + b^n e_-, \tag{11}$$

$$\frac{ae_+ + be_-}{ce_+ + de_-} = \frac{a}{c}e_+ + \frac{b}{d}e_-. \tag{12}$$

Cần chú ý thêm rằng, phép chia sẽ không thực hiện được khi $c = 0$ hoặc khi $d = 0$ hoặc khi cả $c$ và $d$ đều $= 0$. Vậy ở đây không phải chỉ phép chia cho $0$ mới không thực hiện được mà phép chia các số đôi dạng $ce_+$ hoặc $de_-$ cũng không thực hiện được.

Bạn đọc tự mình dễ dàng chứng minh được các công thức trên bằng cách vận dụng các tính chất $(5), (6), (7)$. Từ đó dễ dàng suy ra rằng một phương trình đại số trên các số đôi cho ta hai phương trình đại số trên các số thực và ngược lại.

Ví dụ phương trình bậc hai:

$$(a_1 e_+ + a_2 e_-)(x_1 e_+ + x_2 e_-)^2 + (b_1 e_+ + b_2 e_-)(x_1 e_+ + x_2 e_-) + (c_1 e_+ + c_2 e_-) = 0$$

tương đương với hai phương trình:

$$a_1 x_1^2 + b_1 x_1 + c_1 = 0, \qquad a_2 x_2^2 + b_2 x_2 + c_2 = 0.$$

Phần vừa trình bày ở trên nói lên lý do tại sao có danh từ «số đôi». Và cũng có thể nói, xét về một phương diện nào đó, khi dùng được số đôi trong các tính toán thì năng suất tính toán tăng gấp đôi.

Cuối cùng xin giới thiệu với các bạn rằng trong toán học người ta gọi các «lệnh» bằng một danh từ nghe có vẻ bác học hơn, đó là danh từ «toán tử».
