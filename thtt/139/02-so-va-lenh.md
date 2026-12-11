---
layout: thtt_article
title: "Số và lệnh"
slug: "02-so-va-lenh"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 139
month: "9–10"
year: 1984
magazine_pages: "3–5"
lang: vi
permalink: /thtt/139/02-so-va-lenh/
---

Các số thông thường (số thực) còn có gì đáng suy nghĩ nữa nhỉ? Nhưng chỉ việc đổi cách nhìn thì lại lắm điều mới xuất hiện, ít ra cũng là mới đối với những người chỉ có kiến thức toán học phổ thông. Ta hãy lấy một phép nhân hai số thực, chẳng hạn $3 \cdot 4$. Ta có thể coi «$3$» là một lệnh và «$4$» là vật chịu lệnh: lệnh «$3$» tác dụng lên vật «$4$» làm cho vật này trở thành vật «$12$». «Lệnh» và «Vật» ở đây đều là số thực.

Nếu ta thực hiện liên tiếp lệnh «$3$» rồi lệnh «$5$» lên vật «$4$», cụ thể là $5 \cdot (3 \cdot 4)$, thì ta được vật «$60$». Ta cũng được kết quả đó, nếu ta chỉ thực hiện có một lệnh duy nhất là «$15$» lên vật «$4$». Như thế người ta nói rằng lệnh «$15$» là tích của hai lệnh «$3$» và «$5$» xét theo thứ tự đó (ở đây thứ tự không quan trọng nhưng sau đây, khi mở rộng khái niệm «lệnh», chúng ta sẽ thấy rằng thứ tự này là quan trọng). Một cách tổng quát, ta nói rằng tích của hai «lệnh» (lấy theo một thứ tự nào đó) là một «lệnh» duy nhất có tác dụng lên trên mỗi «vật» giống như tác dụng của việc thực hiện liên tiếp hai «lệnh» đã cho, (theo thứ tự đã cho) lên cùng «vật» đó.

Rõ ràng cách nhìn mới này cho phép ta mở rộng các «lệnh» và các «vật» ra ngoài phạm vi các số thực. Nói chính xác hơn thì ở đây có «lệnh» $L$, «vật chịu lệnh» $V$ và «Kết quả sau khi lệnh đã thi hành» $Q$, tất cả đều là số thực. Sau đây, khi mở rộng, có cái không còn là số thực nữa. Ta hãy đi từng bước:

**Bước thứ nhất:** $V$ và $Q$ là những cặp số thực sắp thứ tự còn $L$ vẫn là số thực. Ta quy ước rằng, «lệnh» $c$ tác động lên «vật» $(a, b)$ với $a, b, c$ là những số thực thì cho ta «vật» $(ca, cb)$ là cặp số thực $ca$ và $cb$.

**Bước thứ hai:** $L$ và $V$ đều là cặp số thực sắp thứ tự, còn $Q$ là số thực.

Ta quy ước rằng «lệnh» $(p, q)$ tác động lên «vật» $(a, b)$ thì cho kết quả là số thực $pa + qb$.

**Bước thứ ba:** $L, V, Q$ đều là cặp số thực.

Ta quy ước rằng «lệnh» $(p, q)$ tác động lên «vật» $(a, b)$ thì cho kết quả là cặp số thực $(pa, qb)$.

**Bước thứ tư:** $L$ là hai cặp số thực sắp thành một bảng gồm một cặp ở trên và một cặp ở dưới, $V$ là một cặp số thực và $Q$ cũng là một cặp số thực.

Ta quy ước rằng «lệnh» $\begin{pmatrix} p & q \\ r & s \end{pmatrix}$ tác động lên «vật» $(a, b)$ thì cho kết quả là cặp số thực $(pa + qb,\ ra + sb)$.

Ta sẽ viết lại bốn quy ước ở bốn bước nói trên như sau:

$$c \cdot (a, b) = (ca, cb) \tag{1}$$

$$(p, q) \cdot (a, b) = pa + qb \tag{2}$$

$$(p, q) \cdot (a, b) = (pa, qb) \tag{3}$$

$$\begin{pmatrix} p & q \\ r & s \end{pmatrix} \cdot (a, b) = (pa + qb;\ ra + sb) \tag{4}$$

Đến đây, chắc bạn đã háo hức muốn mở rộng đi xa hơn nữa. Nhưng thôi, ta hãy tạm dừng ở bước thứ tư để đi sâu cái đã. Ta chú ý rằng $(4)$ thực chất là áp dụng hai lần $(2)$, lần thứ nhất áp dụng «lệnh» $(p, q)$ vào «vật» $(a, b)$ để có $pa + qb$, lần thứ hai áp dụng «lệnh» $(r, s)$ vào «vật» $(a, b)$ để có $ra + sb$.

Ta lại chú ý rằng, nếu trong $(4)$, «lệnh» $\begin{pmatrix} p & q \\ r & s \end{pmatrix}$ có dạng $\begin{pmatrix} c & 0 \\ 0 & c \end{pmatrix}$ thì kết quả ở vế sau của $(4)$ sẽ giống y như kết quả ở vế sau của $(1)$:

$$\begin{pmatrix} c & 0 \\ 0 & c \end{pmatrix} \cdot (a, b) = (ca, cb).$$

Vậy hai «lệnh» $c$ và $\begin{pmatrix} c & 0 \\ 0 & c \end{pmatrix}$ có thể coi như là một. Đặc biệt hai «lệnh» $1$ và $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ đều là lệnh «để nguyên» và hai lệnh $0$ và $\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$ đều là lệnh «triệt tiêu» vì:

$$1 \cdot (a, b) = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} \cdot (a, b) = (a, b), \qquad 0 \cdot (a, b) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} \cdot (a, b) = (0, 0).$$

Ta cũng chú ý rằng, nếu trong $(4)$ «lệnh» $\begin{pmatrix} p & q \\ r & s \end{pmatrix}$ có dạng $\begin{pmatrix} p & 0 \\ 0 & q \end{pmatrix}$ thì kết quả ở vế sau của $(4)$ sẽ giống như kết quả ở vế sau của $(3)$.

Tóm lại, mở rộng như ở $(4)$ là đã bao trùm các mở rộng ở $(1)$ và $(3)$ và là việc thực hiện hai lần mở rộng ở $(2)$. Cho nên ta tập trung nghiên cứu mở rộng $(4)$ và ta thấy ngay nhiều điều mới, có vẻ kỳ lạ nữa, xuất hiện:

**Lũy linh.** Ta thử xét lệnh $\alpha = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Đem $\alpha$ tác động vào một cặp $(a, b)$ nào đó, theo $(4)$, ta có cặp $(b, 0)$; tiếp theo đó ta lại cho $\alpha$ tác động lần nữa vào cặp $(b, 0)$; cuối cùng ta được cặp $(0, 0)$. Như vậy $\alpha^2$ tác động vào cặp $(a, b)$ giống y như lệnh «$0$». Vậy ta có thể viết:

$$\alpha^2 = 0 \quad (\text{nhưng } \alpha \ne 0 \text{ vì tác động của lệnh } \alpha \text{ khác tác động của lệnh } 0).$$

Từ đó suy ra: $\alpha^3 = \alpha^2 \cdot \alpha = 0 \cdot \alpha = 0$ rồi dần dần suy ra:

$$\alpha^n = 0 \quad \text{với mọi số tự nhiên } n \ge 2.$$

Ta gặp một sự kiện mới lạ: một phần tử $\alpha \ne 0$ nhưng mọi lũy thừa bậc từ $2$ trở lên của nó đều bằng không. Một phần tử như vậy gọi là một phần tử «lũy linh».

**Lũy đẳng.** Ta thử xét lệnh $\beta = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$. Đem $\beta$ tác động vào một cặp $(a, b)$ nào đó, theo $(4)$, ta có cặp $(a, 0)$; tiếp tục tác động $\beta$ vào cặp $(a, 0)$ ta vẫn được cặp $(a, 0)$. Vậy $\beta^2$ cũng tác động lên cặp $(a, b)$ giống như $\beta$, tức là $\beta^2 = \beta$.

Từ đó $\beta^3 = \beta^2 \cdot \beta = \beta \cdot \beta = \beta$, rồi suy ra $\beta^n = \beta$ với mọi số tự nhiên $n$.

Ta gặp một sự kiện mới lạ khác: một phần tử $\beta$ khác $1$ và khác $0$ mà mọi lũy thừa của nó đều bằng nó. Một phần tử như vậy gọi là một phần tử «lũy đẳng».

**Căn bậc hai của $-1$.** Ta thử xét lệnh $i = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Đem $i$ tác động vào một cặp $(a, b)$ nào đó, theo $(4)$, ta có cặp $(-b, a)$; tiếp tục tác động $i$ vào cặp $(-b, a)$, ta được cặp $(-a, -b)$. Vậy tác động của $i^2$ giống y hệt như tác động của lệnh «$-1$». Vậy $i^2 = -1$.

Dĩ nhiên $-i = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ cũng có bình phương bằng $-1$. Dễ hiểu làm sao. Thế mà ngày xưa người ta không hiểu nổi và gọi $i$ là số ngu ngốc đấy!

**Căn bậc hai của $1$.** Ai chả biết $+1$ và $-1$ đều có bình phương bằng $1$. Nhưng đâu đã hết. Ta hãy xét lệnh $e = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Rõ ràng đó không phải là lệnh «giữ nguyên». Nhưng bạn tự mình có thể thử để thấy rằng $e^2$ là «lệnh» «giữ nguyên». Vậy $1, -1, e$ và $-e$ đều có bình phương bằng $1$.

**Ước của không.** Ta hãy áp dụng lệnh:

$$p = \begin{pmatrix} 1 & -2 \\ -2 & 4 \end{pmatrix}$$

vào cặp $(a, b)$. Theo $(4)$, ta có cặp $(a - 2b,\ -2a + 4b)$. Ta lại áp dụng lệnh:

$$q = \begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}$$

vào cặp $(a - 2b,\ -2a + 4b)$. Theo $(4)$, ta được cặp $(0, 0)$. Vậy: tích $qp = 0$ mặc dù $p \ne 0$, $q \ne 0$. $q$ và $p$ gọi là các ước của không, một điều cũng mới lạ.

**Tích hai lệnh nói chung không giao hoán.** Bạn cứ thử tính mà xem. Trên kia $qp = 0$ nhưng $pq \ne 0$.

Rõ ràng ta bước vào một thế giới mới, mở rộng thế giới mà ở đó các «lệnh» là các số thực. Chắc bạn háo hức muốn bước vào thế giới đó. Nhưng đi vào đây, phải rất cẩn thận như khi bước vào một bãi mìn. Chẳng hạn vào đây, nếu gặp đẳng thức $ab = ac$ với $a \ne 0$, chớ vội ước lược để có $b = c$. Vì $ab = ac$ cho ta $ab - ac = 0$ hay $a(b - c) = 0$ nhưng $a(b - c) = 0$ có thể xảy ra với $a \ne 0$ và $b - c \ne 0$ tức $b \ne c$. Hoặc phải rất cẩn thận với thứ tự các thừa số trong một tích. Dù vậy, lòng háo hức đối với cái mới chắc sẽ thúc đẩy bạn sắm một máy dò mìn để đi vào bãi mìn đó.

Cuối cùng xin nói rằng, tôi gọi «lệnh» cho nó nôm na, còn trong toán học người ta gọi các «lệnh» bằng một danh từ văn vẻ hơn là: «toán tử».
