---
layout: thtt_article
title: "Định lí Jordan"
slug: "05-dinh-li-jordan"
section: "Tìm hiểu toán học hiện đại"
author: "Văn Như Cương"
issue: 133
month: "9–10"
year: 1983
magazine_pages: "11–13"
lang: vi
permalink: /thtt/133/05-dinh-li-jordan/
---

**1.** Trên mặt phẳng $P$ vẽ một đường tròn $C$. Đường tròn này chia mặt phẳng thành hai miền. Về mặt trực quan điều đó thật là hiển nhiên. Nếu xem $P$ như một tờ giấy và dùng kéo cắt theo đường tròn $C$ thì ta sẽ được hai miếng: một là hình tròn và một là tờ giấy khuyết hình tròn. Nếu thay đường tròn $C$ bằng một đường elip, hoặc một hình vuông, một tam giác, v.v..., thì kết quả cũng tương tự.

Bây giờ ta hãy thay $C$ bằng một đường cong kín (không tự cắt) bất kỳ, chẳng hạn một đường gấp khúc kín như trên hình vẽ 1.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Một đường gấp khúc kín không tự cắt phức tạp">
  <figcaption>Hình 1</figcaption>
</figure>

Liệu đường cong này có chia mặt phẳng thành hai miền hay không? Rõ ràng là trường hợp này ít hiển nhiên hơn nhiều so với các trường hợp trên. Tuy nhiên cũng có thể dự đoán rằng câu trả lời cũng giống như các trường hợp trên. Có nghĩa là: *«Mọi đường cong kín (không tự cắt) trên mặt phẳng $P$ luôn luôn chia mặt phẳng thành hai miền, một miền trong và một miền ngoài»*.

Định lí này được Camille Jordan (1838–1922) phát biểu lần đầu tiên trong cuốn *«Giáo trình giải tích»* nổi tiếng của ông — cả một thế hệ các nhà toán học lớn đã tìm thấy ở cuốn sách những tư tưởng của toán học hiện đại, và những phương pháp lập luận chính xác. Chứng minh của Jordan về định lí trên rất dài dòng, rắc rối và điều đáng ngạc nhiên hơn là không hoàn toàn triệt để. Các nhà toán học đã phải bỏ nhiều công sức để khắc phục những thiếu sót trong chứng minh đó. Chứng minh chặt chẽ đầu tiên của định lí Jordan rất phức tạp và rất khó hiểu ngay cả đối với những người có trình độ toán học tốt. Gần đây, người ta tìm thấy một vài cách chứng minh đơn giản hơn. Cái khó khăn chủ yếu của định lí là lớp các đường cong kín rộng hơn rất nhiều so với lớp các đa giác chẳng hạn, hoặc so với lớp các đường cong «trơn». (Có thể hình dung một cách trực quan «đường cong kín» như sau: lấy một sợi dây mảnh, nối hai đầu lại thành một vòng dây và đặt nó tùy tiện lên mặt phẳng sao cho nó không tự cắt. Một cách chính xác, đường cong kín được định nghĩa như là ảnh của đường tròn qua một phép biến đổi liên tục hai chiều).

**2.** Dưới đây sẽ trình bày chứng minh định lí Jordan cho trường hợp đa giác (ta luôn luôn hiểu là đa giác đơn, tức là không tự cắt, nhưng không nhất thiết là lồi). Tuy trường hợp này chưa tổng quát nhưng vẫn thường gặp trong nhiều bài toán quan trọng cụ thể, chúng ta sẽ chứng minh rằng:

*Nếu $S$ là một đa giác nằm trong mặt phẳng $P$ thì tập hợp $P \setminus S$ được chia làm hai tập con $A$ và $B$ với các tính chất sau đây:*

1) *Hai điểm thuộc cùng tập hợp $A$ (hoặc cùng tập hợp $B$) có thể nối với nhau bằng một đường gấp khúc không cắt $S$.*

2) *Bất kỳ đường gấp khúc nào nối một điểm thuộc tập $A$ với một điểm thuộc tập $B$ đều cắt $S$.*

**Chứng minh:** Ta hãy cố định trong mặt phẳng $P$ một tia nào đó không song song với bất kỳ một cạnh nào của đa giác $S$.

Với mỗi điểm $p \in P \setminus S$ ta hãy vẽ một tia có gốc $p$ và song song với tia cố định đã chọn, rồi đếm số giao điểm của tia vừa dựng với $S$. Nếu số giao điểm đó là chẵn (hoặc lẻ) thì ta nói rằng điểm $p$ có *chỉ số chẵn* (hoặc có *chỉ số lẻ*).

Ta cần quy ước thêm trong trường hợp tia vừa dựng đi qua một điểm đỉnh của đa giác $S$. Khi đó:

a) Nếu hai cạnh của $S$ xuất phát từ đỉnh đó nằm về một phía của tia, thì đỉnh đó không tính là một giao điểm. Những đỉnh như vậy gọi là *đỉnh loại 1*.

b) Nếu hai cạnh của $S$ xuất phát từ đỉnh đó nằm về hai phía của tia, thì đỉnh đó được tính như là một giao điểm. Những đỉnh này được gọi là *đỉnh loại 2* (xem hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-05-h2.svg' | relative_url }}" alt="Hình 2: Đếm số giao điểm của tia xuất phát từ P với đa giác S">
  <figcaption>Hình 2</figcaption>
</figure>

Ta chứng minh một số tính chất đơn giản của «chỉ số».

1) *Nếu đoạn thẳng $AB$ không cắt $S$ thì hai điểm $A$ và $B$ có cùng chỉ số (tức là cùng chẵn hoặc cùng lẻ).* Thật vậy, nếu ta xét một điểm $M$ thay đổi từ $A$ đến $B$ với các tia gốc $M$ tương ứng, thì số giao điểm của tia đó với $S$ chỉ thay đổi khi tia đó đi qua một đỉnh của $S$. Nhưng theo quy ước a) và b) thì khi đó hoặc là số giao điểm không thay đổi (trường hợp b) hoặc số giao điểm được $\pm 2$ (trường hợp a). Như vậy chỉ số của $M$ trên đoạn $AB$ không thay đổi.

2) *Nếu $A$ và $B$ là hai điểm có thể nối với nhau bởi một đường gấp khúc không cắt $S$ thì $A$ và $B$ có cùng chỉ số.* Tính chất này là hệ quả trực tiếp của tính chất 1).

3) *Nếu đoạn thẳng $AB$ chỉ cắt $S$ tại một điểm không phải đỉnh loại 1 thì chỉ số của $A$ và $B$ phải khác nhau.*

Thật vậy, giả sử $AB$ cắt một cạnh nào đó của $S$ tại $O$ và không cắt cạnh nào khác.

Nếu $AB$ song song với tia đã chọn thì rõ ràng số giao điểm ứng với tia gốc $A$ và tia gốc $B$ hơn kém nhau một đơn vị. Vậy chỉ số $A$ và $B$ khác nhau.

Nếu $AB$ không song song với tia đã chọn thì ta hãy lấy trên đoạn $AO$ một điểm $A'$ và trên đoạn $OB$ điểm $B'$. Dễ dàng thấy rằng nếu ta chọn $A'$ và $B'$ khá gần $O$ thì chỉ số của chúng khác nhau (bạn đọc hãy chứng minh điều đó). Nhưng vì chỉ số của $A$ và $A'$, của $B$ và $B'$ đều giống nhau (tính chất 1) nên suy ra chỉ số của $A$ và $B$ khác nhau (xem hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-05-h3.svg' | relative_url }}" alt="Hình 3: Đoạn thẳng AB cắt đa giác S tại điểm O">
  <figcaption>Hình 3</figcaption>
</figure>

Bây giờ ta hãy chia tập hợp $P \setminus S$ thành hai tập con như sau: tập $A$ gồm những điểm có chỉ số chẵn và tập $B$ gồm những điểm có chỉ số lẻ.

Trước hết ta thấy rằng nếu $A$ và $B$ là hai điểm sao cho $A \in \mathcal{A}$ và $B \in \mathcal{B}$ thì mọi đường gấp khúc nối $A$ và $B$ đều cắt $S$ vì nếu có một đường gấp khúc như thế không cắt $S$ thì theo tính chất 2) $A$ và $B$ phải có cùng chỉ số, tức là cùng thuộc tập $A$, hoặc cùng thuộc tập $B$.

Bây giờ giả sử $C$ và $D$ là hai điểm cùng thuộc tập hợp $A$ (trường hợp cùng thuộc $B$ lập luận hoàn toàn tương tự). Ta phải chứng minh rằng có một đường gấp khúc nối $C$ và $D$ mà không cắt $S$.

Nếu đoạn thẳng $CD$ không cắt $S$ thì không còn gì phải chứng minh nữa. Ta hãy xét trường hợp đoạn $CD$ cắt $S$, và gọi $C'$ là giao điểm gần $C$ nhất, $D'$ là giao điểm gần $D$ nhất (mà $C'$ và $D'$ không phải là đỉnh loại 1) (xem hình 4).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/133/figures/fig-05-h4.svg' | relative_url }}" alt="Hình 4: Dựng đường gấp khúc nối C và D không cắt đa giác S">
  <figcaption>Hình 4</figcaption>
</figure>

Gọi $C_1$ là một điểm trên đoạn $CC'$ và khá gần $C'$. Từ $C_1$ ta xây dựng một đường gấp khúc «song song» với một trong hai phần của $S$ nối $C'$ và $D'$ (đường nét đứt trên hình vẽ) và gọi $D_1$ là giao điểm của đoạn $CD$ với đường gấp khúc vừa dựng. Điểm $D_1$ sẽ nằm trên đoạn $CD'$ hay đoạn $D'D$?

Ta thấy rằng $C, C_1, D_1, D$ đều cùng thuộc tập $A$ (vì chỉ số của chúng giống nhau). Nếu $D_1$ nằm trên đoạn $CD'$ tức là đoạn thẳng $D_1 D$ cắt $S$ tại $D'$ thì theo tính chất 3) chỉ số của $D_1$ và $D$ phải khác nhau. Bởi vậy $D_1$ phải nằm trên đoạn thẳng $D'D$.

Từ đó suy ra rằng ta có thể nối $C$ với $D$ bởi một đường gấp khúc không cắt $S$; đường gấp khúc đó gồm đoạn $CC_1$, rồi tiếp đến đường gấp khúc đã dựng nối $C_1$ với $D_1$ và cuối cùng là đoạn thẳng $D_1 D$.

Vậy định lí Jordan cho đa giác đã được chứng minh.

Tập hợp $A$ gồm những điểm có chỉ số chẵn sẽ là «miền ngoài» của đa giác $S$. Thật vậy nếu ta lấy một điểm khá xa theo hướng của tia đã chọn thì dễ thấy rằng nó có chỉ số chẵn (số giao điểm bằng $0$) bởi vậy nó thuộc $A$. Tập hợp $B$ gồm những điểm có chỉ số lẻ là «miền trong» của đa giác.

Dầu cho một đa giác phức tạp và rắc rối như thế nào (kiểu như hình vẽ 1) bao giờ ta cũng có thể xác định dễ dàng một điểm nào đó là nằm trong hoặc nằm ngoài đa giác. Chỉ cần vẽ qua điểm đó một tia và đếm số giao điểm. Nếu số giao điểm là chẵn thì điểm đó nằm ngoài đa giác, nếu số giao điểm là lẻ thì điểm đó nằm trong đa giác.
