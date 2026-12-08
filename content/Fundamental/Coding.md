---
title: 🧑‍💻 코딩
summary: Coding Convention, Design Principle
date: 2020-03-16 21:13:05 +0100
updated: 2026-06-24 08:44:51
tags: fundamental
---

## 요약

코딩을 어떻게 하면 좋은 코드가 나올까? SOLID, DRY, YAGNI 등 많은 코딩, 디자인 가이드가 있다.

---

## SOLID

**Abstraction, One Behavior class, Encapsulation**

- S 하나의 클래스는 한 가지 일만, 변경하기 위한 이유는 하나만 갖고 있어야 한다.
- O 확장에는 열려있고, 변화에는 닫혀 있어야 한다
- L 하위 클래스는 기존 클래스와 치환되어도 동작 해야 한다
- I 인터페이스를 작게 하고, 클라이언트가 사용 안하는 함수는 공급도 안하게 한다.
- D 추상화에 의존해라. 구체적인 것 말고.

#### Single reason

변경하기 위한 이유는 버그 수정이나 리팩토링일 때가 아니라 디자인 설계 시의 얘기

#### DIP를 통해 외부 라이브러리 대신 임의의 객체를 만들어 테스트하기 용이해진다.

테스트 시에 외부 API의 기능을 테스트하는게 아니라 내 구현을 테스트한다.

## OOP

- **Encapsulation, Composition, Inheritance, Delegation, Polymorphism, Open recursion**
- same Input, should same output
- Encapsulation = Module?
  - Encapsulation is hide the value

#### 폴리모피즘

객체 생성 시 고정된 객체를 만드는 것이 아니라 기준만 만들고 실제 구현은 각
상황에 맞게 수정할 수 있게 하는 것

인터페이스나 추상클래스를 이용하여 상속해 여러 객체를 하나의 기준으로 만드는 것
그리고 이를 이용하여 오버라이딩 하여 각 객체에 맞게 재구현할 수 있는 것

하나의 객체를 다양한 방법으로 사용할 수 있게 하는 것

#### 상속, 위임(Composition)

상속

- 물건에서 인터넷용과 아닌 것을 구현할 때 물건의 속성은 공통으로 가지게 해서
  수정을 한 곳에서 하게 할 수 있다.
- 상속 받는 객체가 많아지면 그 중에 몇개만 같은 속성을 원할 때 상속이 깨지던가,
  중복된 구현을 각자 하던가 해야하는 상황이 오게 된다.
- 아키텍처에서 정책과 세부사항을 분리해야 한다고 하는 것처럼 상속도 이 부분을
  고민해야 한다.

상속 대신 위임을 이용하라고 하는데, Go에서 interface는 구성의 방식인가?

- 덕 타이핑이 위임인가?
  - 맞다고 할 수 있다.
  - https://mingrammer.com/translation-go-and-oop/#3-컴포지션-composition

위임으로 상속의 장점을 취하고 단점을 완화할 수 있는 것인가?

- 상속이 더 간단하게 구현되지만 구성으로도 똑같은 느낌을 낼 수 있다.
- 구성 방식으로 하면 처음부터 어떤 것을 고정하고 어떤 것은 변하게 할지 고민하지
  않아도 된다. 그래서 웬만하면 구성을 쓰라고 하는 것 같다.

#### coupling vs cohesion

내부에서의 변수들의 활용이 잘되면 응집도가 높다고 한다
클래스의 변수를 메소드가 여러개 잘 사용하면 응집도가 높다고 볼 수 있다
각 객체 간 연결이 느슨하게 되있으면 결합도가 낮다고 한다

#### DI, IoC

DI의 이점이 뭐지?

프레임워크와 라이브러리의 차이가 DI의 예시

의존성을 외부에서 주입할 수 있는 스프링의 기능 확인

main에서 한 방향으로 호출하는 방식에서 함수가 접근하는 방식으로 갔을 때의 장점은?

생성자로 외부에서 주입해주거나, setter를 이용해서 주입해주는 것이 DI

- 외부에서 주입해주는 것이 main에서 호출하는 흐름과는 같은 방향 같은데?
- 함수 내에서 생성하는게 아니라 외부에서 알려주는 흐름은 화살표가 반대로 되는게 아니라 화살표가 옮겨진 느낌이다. 더 추상화해서 호출한다는 느낌이지 제어 방향이 역전되었다는 느낌은 안든다.
- 함수의 입장에서는 자신이 생성하던 것을 주입 받으니까 역전이긴 하다. 근데 전체 프로그램 입장에서는 같은 흐름 같다.

이렇게 했을 때 라이브러리는 라이브러리로 활용성은 높아지겠는데, 사용자 입장에서는 직접 객체를 주입해줘야 하지 않나?

스프링이 IoC를 지원해준다는게 무슨 뜻이지?

- @Component로 표시해줘서 등록해두고 쓰는 모양이다.
- application.xml이라는 파일에 bean을 정의해준다. 근데 이러면 호출자가 부르는 것에 비해 이득이 있나?
- 또는 빈 생성용 자바 파일을 만들어서 선언해준다.

스프링

- 내가 생각하던 템플릿 제공 프레임워크의 개념의 완성형 버전
- 여기서 나온 개념들을 알아두면 개발에 잘 써먹을 수 있을 것 같다.

AOP

- 라이브러리(모듈)의 재사용성을 높이기 위해 관점을 기준으로 모은다는 개념
- 이에 따르는 추가 개념들이 많은데, 예전 같았으면 이런 개념들을 본질에서 벗어나는 부차적인 것이라 생각해서 보기 싫었을텐데, 라이브러리를 모으기 위한 고민을 하는 지금에서는 다른 사람들이 어떤 방식으로 이 문제를 해결하려고 했는지 보는 좋은 레퍼런스로 느껴진다. 그냥 개념들을 보는 것보다, 나의 고민과 필요가 있어야 다른 내용도 관심이 가는 것 같다.
  - 어떤 접근법으로 보고 있는지 확인하는 차원에서 관심이 간다.

## Clean Code

- Robert C. Martin
- https://gist.github.com/wojteklu/73c6914cc446146b8b533c0988cf8d29

- Meaningful naming

#### Clean code

심플한 코드(클린 코드)를 지향하는 이유는 모든 서비스는 단번에 완성도를 100으로
만들 수 없고 유지보수와 기능추가가 반드시 필요하기 때문에 이를 편하게 하기
위함이다.

## TDD

- at least make test code.
- Test, Log(error handling), API

#### Why Test?

- code make concrete
- [The Art of Software Testing](https://drive.google.com/file/d/13r0fkQbcbd_2DG34l9Mm5VMRk8ewIImS/view?usp=sharing)

#### test

- boundary check

#### BDD, DDD

#### unit testing, system testing

- https://www.geeksforgeeks.org/difference-between-unit-testing-and-system-testing/
- unit testing
- single module base,
- system testing
- depends specific requirement, totally test

#### Refactoring

- 변화는 향상을 가져온다. 마치 책의 퇴고처럼
- 작가가 퇴고를 거듭하며 더 좋은 글이 되는 것처럼 리팩토링을 통해 더 나은 코드를 만들 수 있다
- 리팩토링을 두려워하지 말자

#### 유닛 테스트

유닛 테스트를 어노테이션을 만들어서 입력값만 지정해서 원하는 출력값이 나오는지
확인하면 테스트와 실제 코드가 같이 있게 되어 좋지 않을까?
결과의 멱등성을 유도하는 방향으로 함수를 작성하고.

```
@Test(input1:'1',input2:'2')
def add(a int, b int):
    return a + b
```

복잡한 로직이 필요하거나, 함수 실행 전에 선언해야하는 것들이 있으면 처리가
힘들겠다.

```
Square s = Square{}
s.SetLength(5)

class Square():
    len = ''
    @Test(what input can in here?)
    def SetLength(i int):
        len = i
```

테스트코드를 먼저 적고 테스트 코드만 통과할 정도의 함수만 작성하고 문제가 생기면
추가하는 방식으로 한다

- 주먹구구와 점진적 개선의 차이는 뭘까

#### 기능이 전반적으로 바뀌는 경우 a/b 테스트를 해야한다

블루 그린 배포를 하던지 해서 배포 방식을 상황에 맞게 설정해야겠다

#### Load vs Performance vs Stress test

Reliability, Stability, Response time, Scalability

Performance Test

- it includes Load test and Stress test
- 사용자가 원하는 조건이 있을 때 만족할 수 있는지 확인하기 위해 사용

Load Test

- how much can handle resource of cpu, memory
- verifies whether the application can handle the expected load.

Stress Test

- find the breaking point(maximum point)

> https://stackify.com/load-testing-vs-performance-testing-vs-stress-testing/

#### stage test

#### E2E test

- End to end test

#### Acceptance test

인수 테스트? (인수/인계할 때 그 인수?) 고객이 인수하는? 수락으로 해석해도 되겠다
측정할 수 있는 기준을 마련한다는 것

인수테스트를 기반으로 유닛테스트를 조정할 수 있겠다

기획 -> 기능 -> 스토리 -> 시나리오 -> 테스트

## Error Handling

- Exception File, Network

```
#whitelist?
def do_something:
 if do_something:
  return false

 return true

err = do_something
if err: generateError
```

- 엣지 케이스를 확인한다
- 정상적일 때가 아니라 최악의 상황을 생각한다

#### 에러 처리

예외로 볼것인가 에러로 볼것인가(회복 가능한가 아닌가)
호출자가 에러처리를 할 것인가, 유닛에서 에러처리를 할 것인가
유닛 함수는 리턴값을 항상 가지게 한다

하마님의 블로그 참고
https://hamait.tistory.com/1027?category=250996

포프님의 영상 다시 참조해본다

- caller 에서는 에러가 뜬 것만 확인하고 내부를 알려고 할 필요 없다

에러를 밑단에서 처리하면 프로그램이 뻗을지 말지를 호스트가 선택할 수 없다
에러를 호스트가 처리하면 밑단에서 스택이 잔뜩 쌓여서 호스트에 전달되어야 한다

에러 처리를 어떻게 할지 호스트가 결정해야한다?
밑에서 처리하고 로그만 남긴다?
문제가 생겼는데 에러만 남고 아무 이상이 없으면 문제
문제가 별게 아닌데 정지되도 문제

최대한 정지 없이 문제를 회복해서 진행시켜야 한다

#### 빠른 리턴 vs 리턴은 한 곳에서만

golang의 에러 처리 방식 vs 책 클린 코드에서 나온 리턴을 마지막에만 두자는 얘기

#### 에러 핸들링

리턴을 어떻게 관리해야하나

golang에서는 라이브러리들이 웬만하면 에러를 같이 리턴한다.
Fatal은 최종 사용자가 하는거다

에러의 종류

- 내부적으로 처리해야하는 에러 (file)
- 사용자가 처리할 에러 (network, temporary, null)

golang의 일반 error는 너무 단순해서 에러가 어디서 났는지 확인하기도 쉽지 않다.
어디서, 무슨 원인으로 났는지는 확인할 수 있어야겠다.

에러 처리를 한 곳으로 모아서 처리하는 방식

- errormessage(err)로 만들어서 에러 메시지를 띄우는 설비 프로그램 방식

## Coding Convention

회사의 컨벤션 룰을 따르자. lint도 설정하고

- python -- underscore
- golang -- camel
- `-` vs `_`
- `tab` vs `space`

#### dash(-) vs underscore(\_)

dash

- 타이핑이 쉽다
- 일반인에게 익숙하다

underscore

- 파일 시스템에서 공백 대신 종종 사용된다
- 띄어쓰기와 비슷해보인다

둘 다 camelCase, PascalCase 보다 직관적이다
그럼에도 golang은 camel,Pascal을 쓰고
파이썬은 underscore가 특별한 예약어다.

#### space vs tab

- tab can line cleary
- space little more light

#### 코드에서 주렁주렁 달리는 것

context
log 설정
에러 처리

#### 클래스 기반 언어와 프로토타입 기반 언어

- 클래스 기반 언어: 객체를 정의하고 그것을 쓴다
- 프로토타입 기반 언어: 유사성을 확인해서 가장 유사성이 많은 것을 기준으로 삼는다
- 클래스 기반 언어: 한번 정의한 것은 그대로 사용된다
- 프로토타입 기반 언어: 문맥에 따라 의미가 달라질 수 있다

#### if statement

긍정을 먼저 쓴다?
뒤에 고정값을 둔다?

#### 해피 패쓰만 생각하지 않기

- 나보다 똑똑한 사람들이 만들어내는 예외상황이 생긴다
- 바운더리(경계선) 예외처리 확인 반드시 해야한다.

#### 프로그램에서 어려운 문제

상태 충돌(메모리 데드락)
예외 케이스
일관될 수 없는 상황

#### 개발

1. 확장성을 생각한다. (가독성, 모듈)
2. 요구사항을 퀄리티 있게 개발한다
3. 엣지 케이스를 확인한다 (최악의 상황을 대비한다)

#### 코드 짤때 고려할점

응집도 결합도
동시성 (병목)
멱등성
가독성
에러처리

#### 큰 common.js 파일이나 util.js파일은 라이브러리 재사용성을 좋게해주지 못한다

---

#### Language Design Principle

[C](Software.md#History)
[[Python#The Zen of Python]]
[[Golang#Philosophy]]

#### Internal Link

[[Architecture#Goal]]
[[*MIMO 미니멀 프로젝트#Project start]]
[[Think#개발의 목표]]
[[Information#비판 대신 진취적 개선에 에너지를 쏟는다.]]
[[Think#Safety programming]]
[[Think#가려움을 해결한 방법 1]]
[[Architecture#Check Point]]
[[Technology#Functional_Programming]]

## Reference

- https://en.wikipedia.org/wiki/SOLID
- https://en.wikipedia.org/wiki/Object-oriented_programming
- https://www.freecodecamp.org/news/object-oriented-programming-concepts-21bb035f7260/
- https://chodragon9.github.io/blog/easy-code/
- https://github.com/rwaldron/idiomatic.js/blob/master/translations/ko_KR/readme.md

---

## Code

#### statement, expression

for, if, while은 statement,
map, filter는 expression

#### code design

main - 메인에서 동작만 나타낸다. 구현은 다른 파일에서 한다

```
func main() {
  init()
  get()
  set()
  health()
  doSomething()
}
```

http_server - http로 렌더링하는 작업만 수행한다
logic - 인터페이스를 받아서 인터페이스를 구현한다

```
type s struct {

}
func (s struct) init() {

}
```

메인은 전체 흐름
에러 처리는 내부에서 처리?
메인 파일은 의미가 있어야 하고, 세부 구현은 적지 않도록...

```
func main() {
    if err := initHTTPServer(); err != nil { log.Println(err) }
    if err = addHealthCheck(); err != nil { log.Println(err) }
    if err = addLogic(); err != nil { log.Println(err) }
    if err = addLoggig(); err != nil { log.Println(err) }
    if err = runHTTPServer(); err != nil { log.Println(err) }
}
```

# Python

summary : Beautiful, Explicit, Simple, Complex than complicated.

## The Zen of Python

- _Beautiful_ is better than ugly.
- _Explicit_ is better than implicit.
- _Simple_ is better than _complex_.
- _Complex_ is better than complicated.
- Special cases aren't special enough to break the rules.
- Although _practicality_ beats purity.

## Key Point

- what is an object, class
  - module is not class. module can't do inheritance
  - but module can contains class
- generators (how to use, when is useful), yield
- interpreter, dynamic type
- floor division?
- [GIL](Computer_Architecture#GIL is mutex for python to prevent use object by multi thread.)
- debugging
- wrapper
- what is python? What are the benefits of using python?
  - object
  - modules
  - threads
- How Python is interpreted
- How memory is managed in python
  - Python memory is managed by python private heap
- What are Python decorators?
- What is the difference between list and tuple?
- What is Dict and List comprehensions are?
- Why lambda forms in python does not have statements?
- Runtime return?
- What is a pass in Python
- What is docstring in Python?
- How are arguments passed by value or by reference
- How can you share global variables across modules

[[Software#pointer vs reference]]
[[Data#Python]]

#### compiler

CPython

- 기본적으로 python 설치 후 실행하면 이 컴파일러로 실행된다
- 파이썬은 C로 구현되기 때문에 C로 구현된 컴파일러로 제작되었다
- C언어로 작성된 컴파일러가 파이썬 코드를 읽어 바이트코드로 컴파일하여
  인터프리터로 실행한다
- 파이썬에서 C를 이용하는 라이브러리(e.g. NumPy)들이 있는데 이것들을 실행하는데는
  CPython을 써야 했었다.
- https://lgphone.tistory.com/m/128?category=913302

Cython이라는 C로 변환 후 컴파일하는 컴파일러도 있다.

PyPy

- python으로 구현된 컴파일러
- JIT (just in time)
  - 인터프리터의 단점을 보완하기 위해 나온 방식
  - 인터프리터 방식으로 실행하다가 (적절한 시점에) 네이티브 코드로 변경하여
    캐싱해 직접 실행
  - meta-tracing
  - https://j.mearie.org/post/5125952364/why-is-pypy-faster-than-cpython
- RPython
  - static python compiler
  - 파이썬의 동적인 부분을 없애 정적인 결과물로 만들어 속도 향상을 한다
  - 인터프리터를 만드는 컴파일러
- RPython이 만든 인터프리터를 이용해 실행함으로써 읽는 코드의 상태가 다르다.
  - 인터프리팅 자체의 속도가 빨라진다
- RPython + JIT로 속도 향상을 이루었다

#### 파이썬 self

super, self

- 인스턴스
  - `a = Test()`
    할 때 생기는 a
- 네임스페이스

  - 클래스 생성 시 파이썬 기본 함수 목록에 저장된다
    이것이 네임스페이스
    클래스 내부의 인자는 네임스페이스 안에 딕셔너리 형태로 저장됨
  - 인스턴스 생성시에도 네임스페이스에 저장된다
    ```py
    dir()
    #['Test', '__builtins__', '__doc__', '__loader__', …]
    ```

- self 는 해당 객체의 인스턴스를 가르킨다
- 주소값이 들어간다고 보면 될 것 같다

```py
class Test():
 def test():
  print("test1")
 def test2(self):
  print("test2")
 print(id(self))
 Test.test()
 a = Test()
 print(a.test())
 #self인자가 없다고 에러 발생
 print(a.test2())
 #test2
 #test2의 주소값 출력
 print(Test.test())
 #a.test()와 달리 에러 발생 안함
 #test1
```

#### Python concept with id() function.

Everything is an Object in Python

- Even function and class, id()

variable Assignment and Aliasing

- `hello = 'Hello world'`
- `world = hello`
- hello's id equal with world's id

`==` operator, `is` operator

- `==` compares the value
- `is` compares the identities(i.e. memory addresses)

integer caching

- -5 ~ 255 are caching

shallow and deep copies

- shallow copy make new object.
- deep copy make new object and if layer has a nested layer, recursively copy

a = 1000 을 해놓고 a+=1을 하면 a의 주소는 변한다
다시 a = 1000 을 하면 1000의 주소는 할당해제 되고 가비지컬랙터가 수거해가서
새로운 주소가 할당된다
할당되었다는 것은 메모리를 차지하고 있다는 것.
가비지 컬렉터가 수거해가나? 언제? del 명령어가 있다
-5 에서 256이 기본적으로 할당되어 있어서 아이디가 고정되는 것

#### shallow copy, deep copy

파이썬은 기본적으로 대입 연산 시 값이 아닌 레퍼런스를 참조한다.

- 그냥 대입하면 레퍼런스를 참조해버리는데, 참조를 원하지 않을 때 copy를 쓴다
- 배열형 객체가 아니라면 새로운 값 입력 시 객체가 변경되므로 copy를 쓸 일이 없다

deep copy와 shallow copy의 차이는 중첩된 배열처럼 중첩된 구조에서 차이를 보인다.

```py
import copy
a = [[1,2,3],[4,5,6]]
b = a
c = copy.copy(a)
d = copy.deepcopy(a)
id(a) # 0x0000
id(b) # 0x0000
id(c) # 0x0600 임의의 값. a와 다르다는 의미
id(d) # 0x0800 임의의 값. a와 다르다는 의미

a[0][0] = 0
print(a) # [ [0,2,3], [4,5,6] ]
print(b) # [ [0,2,3],[4,5,6] ]
print(c) # [ [0,2,3],[4,5,6] ] 중첩 된 곳을 참조해버렸다
print(d) # [ [1,2,3],[4,5,6] ]

a[0] = [1]
print(a) # [ [1],[4,5,6] ]
print(b) # [ [1],[4,5,6] ]
print(c) # [ [0,2,3],[4,5,6] ]
print(d) # [ [1,2,3],[4,5,6] ]
```

copy.copy() 는 [:]와 동일하다

is 는 객체를 확인하고, ==은 값을 확인한다

#### Built-in functions

- https://docs.python.org/3/library/functions.html
- abs max min pow sum round divmod
- all any filter map sorted zip
- enumerate range len
- chr hex ord oct
- id input isinstance open dir eval
- str tuple type list int

## Miscellaneous

#### 한글 사용

맨 위에 `#-*- coding:utf-8 -*-` 입력

#### requests

```py
import requests
data = {'id':'12','password':'12'}
URL = 'url'
res = requests.post(URL,data=data)
```

#### 파일 입출력

F = open('C:\test.txt')
F.read() - 전체 입력
F.readline() - 한 줄만 입력
F.readlines() - 반환값이 리스트
.split()

#### 정규식

```
import re
.compile
.sub(pattern,replace,string,count,flag) - 찾아바꾸기
.search
.match
.findall
.group
```

#### lambda python pandas parsing csv

- https://stackoverflow.com/questions/39303912/tfidfvectorizer-in-scikit-learn-valueerror-np-nan-is-an-invalid-document

#### reminder recommend python

- Filtering method
  - Demographic Filtering
  - Content Based Filtering
  - Collaborative Filtering- https://www.kaggle.com/ibtesama/getting-started-with-a-movie-recommendation-system
- ? find visualization system about csv file for weight manage
- upload lambda with pandas, scikit-learn
  - https://medium.com/@korniichuk/lambda-with-pandas-fd81aa2ff25e

#### 비동기 프로그래밍

- asyncio
  - get_event_loop() - asyncio 시작
  - loop.run_until_complete() - 이벤트 루프 시작
- 그린 스레드
- 스케쥴링을 하드웨어가 아닌 애플리케이션 코드가 대신한다.
- Gevent 는 그린스레드 + eventlet 이다
- 비동기 프로그래밍 = non-blocking i/o ?

#### python @classmethod @staticmethod

- classmethod has class argument
- staticmethod hasn't self. but can use statically

#### \*args, \*\*kwargs

- It is convention args is used to how many argument don’t you know
- Kwargs is used to how many argument don’t you know key:value data type as dictionary
- It is no need correct name it can use \*man, \*\*dkdke

#### 표준 라이브러리

파이썬 itertools Collection Counter Dequeue

#### numpy

- array

#### singleton in python

여러 상황에서 하나의 객체를 부를 때 동일한 객체를 부르기 위해 싱글턴패턴을 사용하는데 자바에서는 스태틱으로 정적할당을 해주는데 파이썬에서는 어떻게 하지?

- @staticmethod

싱글턴을 안쓰고 그냥 정적변수 또는 전역변수로 써도 같은 역할을 할 수 있지만 싱글턴은 더욱 확장 가능한 객체로 꾸밀 수 있다

#### if need initial python dependency using this

RUN pip3 install --no-cache-dir pandas sklearn requests
RUN pip3 freeze > requirments.txt

#### pickling and unpickling?

python 객체를 직렬화해서 파일에 저장하고 이용하는 것

- serialize해서 TCP 등으로 전송하기 좋다
- 여러 파일 간 공유하기 좋다
- 프로그램 상태를 저장해서 쓸 수 있다
- https://www.geeksforgeeks.org/understanding-python-pickling-example/
- http://t.ly/xAQL

#### json dumps, loads

dumps - python object -> json
loads - json -> python object

## Defects

what is the 3 worst defects python

- interpreter(and dynamic assignment), I like interpreter, but It has limit
- don't use python2 with 3 하위 호환성
- in web browser, nodejs is better

## WTF

https://github.com/satwikkansal/wtfpython

```py
a = 1
b = 1
# a address = 0x94ce80
# b address = 0x94ce80
```

파이썬에서 -5 부터 256까지는 객체로서 미리 할당되어있다

```py
a = []
b = []
# a address = 0x7feaaaea6540
# b address = 0x7feaaaea65c0
b = [1,2,3]
# b address = 0x7feaaaea65e0
d = []
# d address = 0x7feaaaea65c0
b.append([0,1,2,3,4,5,6,7,8,9])
# b address over d ???
```

## Reference

- [generator](https://realpython.com/introduction-to-python-generators/) -[yield](https://stackoverflow.com/questions/231767/what-does-the-yield-keyword-do/231855#231855)
- [한글 인코딩](https://redscreen.tistory.com/163)

---

# Golang

## Philosophy

- 패키지는 하나의 목적만을 달성합니다
- 에러는 명시적으로 처리합니다
- 빨리 반환하고 깊은 들여쓰기를 피합니다
- 동시성은 호출자에게 맡깁니다
- 고루틴 시작 전, 언제 멈출지 알아야 합니다
- 패키지 레벨 상태를 사용하지 않습니다
- 단순함은 중요합니다
- 패키지 API의 동작을 고정하기 위한 테스트를 작성합니다
- 느리다고 생각된다면, 벤치마크하여 이를 증명합니다
- 중용은 미덕입니다
- 유지보수성은 가치있습니다
- https://docs.python.org/3/library/functions.html

## Key point

- golang is concurrency friendly, I like it.
- garbage collection
- pointer vs reference
- interface
- goroutine

- defer - panic - recover : check source
- garbage collection

#### golang has no class

#### Specification

- new(File) and &File{} are equivalent

#### Auto Rebuild

- [CompileDaemon](https://github.com/githubnemo/CompileDaemon)
- using docker cmd, complicit port
- [gin](https://github.com/codegangsta/gin)
- Good Working

#### go folder management

- what is the better?
- folder separate
- only one folder

#### goroutine

if main function too short. it finish without running goroutine. so time.Sleep needed

#### go http

ServeHTTP와 핸들러에 대한 이해

![http](../img/http.svg)

mux = multiplexer

- 멀티플렉서는 패턴 처리를 여러개 한다는 의미다

Listen - (Handler - ServeHTTP) - Serve?

- mux = handler, 서버가 serve를 할 때 mux를 받는데, 안넣으면 디폴트 mux를 쓴다.
- mux는 ServeHTTP를 구현해야 한다.
- handler interface는 http 패키지에서 정의되있는 것을 보면 ServeHTTP를 갖는
  인터페이스다. 그래서 ServeHTTP만 가지고 있으면 핸들러로 쳐준다.

그러면 ServeHTTP는 어떤 동작을 해야 하는가

- mux라 함은 입력값을 받아서 응답을 해주는 것이다.
- URL을 받아 적합한 연결통로를 찾아서 넘겨준다.
- ServeHTTP의 역할이 mux의 역할
- 요청을 패턴이 일치하는 핸들러를 찾아서 전달해주는 것.

handler, handle, handleFunc, handlerFunc 차이 확인

- handler는 ServeHTTP를 구현하는 interface, response request 활용 가능
- handle은 패턴과 handler를 받아서 쓰는 handler의 wrapper 느낌
- handleFunc는 ServeHTTP를 구현한 객체들을 일일이 생성하는 것이
  불편해서 만들어졌다고 하는데, 잘 모르겠다
  - handleFunc는 두번째 인자로 받는 func을 ServeHTTP가 실행하도록 해놓은
    것 뿐이다. (이 func는 writer와 request를 인자로 가져야 하긴 한다)
  - ServeHTTP가 writer와 request를 가져야 하니까 헷갈렸다.
- handle과 handleFunc는 둘다 패턴과 핸들러를 받아 처리한다.
- handle은 handler를 받고, handleFunc는 일반함수를 handler로 wrapping 해준다.
- handleFunc이 패턴과 함수를 처리한다. http에서는 디폴트 mux에
  연결해준다.
- handlerFunc는 일반 함수를 handler 함수로 wrapping 해준다

```go
http.HandleFunc("/", func())
http.ListenAndServe(":8080", nil)

http.Handle("/", handler)
http.ListenAndServe(":8080", nil)
```

즉 요청을 받으면 ServeHTTP가 실행되고 그 뒤에 원하는 비즈니스 로직을 돌린다.

- gin 내부를 확인해봐도 ServeHTTP가 라우팅으로 연결해주고 있다.
- https://dejavuqa.tistory.com/314

## Library

#### graphql-go

gqlgen

Need update just 2 file

1. `resolver.go` -- implement function
   or `schema.resolvers.go`
2. `schema.graphqls` -- data structure setting

auto generate to gqlgen

- `model.go`
- `generated.go`

## [measure execution time in go](https://coderwall.com/p/cp5fya/measuring-execution-time-in-go)

#### golang

golang library, 실행파일, 서버

build
run
install - build 시 캐시
`mod init <directory>`

- go test 하면 모듈 업데이트 된다
- - go mod tidy 안쓰는 모듈 정리
    클론 한 패키지 처음 세팅 시 js에서는 npm install 해서 바로 셋팅된다
    go에서는 go mod tidy 하고, test ./... 해서 셋팅한다

package 명이 main 인 것은 빌드 시 실행파일로 생성된다
라이브러리는 폴더명과 같이 package 명을 입력해준다
실행파일에서도 라이브러리를 가져다 쓸텐데, 같은 프로젝트에서 만든 라이브러리라면
상대주소 말고 GOPATH/src 밑의 주소를 입력해준다

main 파일을 여러 개 만들고 싶어하는 사람들이 많아서 cmd라는 폴더 안에 폴더를 또
만들어서 여러 개의 실행파일을 만들게 레이아웃을 제안하고 있다

---

- redis
  - https://medium.com/@gilcrest_65433/basic-redis-examples-with-go-a3348a12878e
- mux handler - http handler what's different
- update nav css
- html render
  - static
  - template
  - setting static -> using link `style.css` -> `/style.css`
  - ! go module upgrade fail
  - blackfriday not match path
    - `gopkg.in/russross` -> `github.com/russross`
    - https://github.com/russross/blackfriday/issues/491
  - path.Join("app/index.html") not found
- ! cannot access app directory in docker
  - current directory is /src/app, and execute server using ../server.go
    Then, if i want use app-folder directory is ./ or absolute directory
- use struct in same directory other file
  - `go run a.go b.go` or `go run *.go` or `go install`-run binary

## wasm

`GOOS=js GOARCH=wasm go build -o main.wasm main.go`

- ! dial TCP: Protocol not available
  - WASM app don't allow HTTP
  - how to access Redis - server
- test -> upload mdfile -> show post
  - how to automation upload
- what's different between wasm and was
  - javascript to wasm language
- get file
  - https://github.com/mattn/golang-wasm-example/blob/master/main.go
  - render local path -> URL
- use for HTTP Get
  - use goroutine
  - https://github.com/golang/go/issues/26382
- which protocol use to render post? WASM or HTTP
- what is strength for WASM
  - use server language in browser
  - client-side rendering
- how to use wasm power
  - compiler
  - game
  - calculator
- tinygo
- ! Uncaught (in promise) TypeError: WebAssembly.instantiate(): Import #0 module="wasi_unstable" error: module is not an object or function
- TODO
- https://github.com/golang/go/wiki/WebAssembly

#### defer

defer should have know when close.
Object return something?
defer is so great idea
wow...
it can more light code
after error
go has good error handling method

- in python, try catch finally

calling g
printing g 0
printing g 1
printing g 2
printing g 3
panicking
//4
//defer in g 4
defer in g 3
defer in g 2
defer in g 1
defer in g 0
recovered in f
//returned normally from g
returned normally from f

#### golang context

context는 어떨때 사용하면 좋을까
DB풀 유지하는데는 사용 안하고
API 쓰는데는 사용하는 것 같은데...

- 보안 정보, 분석 정보, 데드라인, 취소 신호, 프로세스 경계 정보등을 가진다
- 대부분 함수 첫번째 인자로 전달
- 구조체에 넣지 말고 함수 인자로 전달
- 커스텀 타입으로 만들지말고 그냥 표준을 써라
- https://medium.com/@laeshiny/go-code-review-comments-%EC%A0%95%EB%A6%AC-47d05fdb49f6

## Defects

#### 고 모듈에서 버전관리가 별로다

시멘틱 버저닝을 지원하지 않고 패키지에 v2처럼 버저닝을 하기를 권장한다.
js에서는 package.json으로 자체 모듈 버저닝뿐 아니라 의존성 관리도 유연하게 할 수 있다.
그래서 시멘틱 버저닝과 체인지로그 관리도 쉽게 할 수 있는데, go는 안된다.

#### 패키지 관리

Golang을 예로 들면, 1.x 버전을 사용하고 있는데 2.x버전이 나오면 자동 업데이트를
하면 안되고 그렇다고 그냥 방치하거나 수시로 들어가서 확인하는 것도 번거롭다.
그렇다면 자신의 레파지토리에 있는 라이브러리들을 읽어서 업데이트 하라고 알림
같은게 오면 좋겠다. 아 그러면 CI 작업 시에 알려주면 되겠다.
npm에서는 패키지 설치할 때 알려줄 수 있다. 근데 이러면 설치랑 업데이트가 섞여서
알아보기 힘들지 않을까

Go에서 패키지 배포를 해봐야겠다
note-server/server와
note-server/data-store를 한 레파지토리에서 따로 임포트해서 쓸 수 있을까?
아니면 data-store를 가져오면 딴 것도 같이 가져와질까?

- 상위 레벨에서 깃 레파지토리를 가져온다. 버전도 함께.

고의 장점이 깃에만 올라가있으면 가져올 수 있다는 것이다.

#### go library

라이브러리를 각각 레포를 만들면 너무 번거롭지 않을까
json으로 리턴을 하고, json으로 입력을 받게 하고 싶다.
다른 형식이 필요하면 어댑터를 붙이면 될 것이고...

#### vs rust

## Reference

- [Go에서 DIP](https://simplear.tistory.com/24)
- [common mistakes in go](http://devs.cloudimmunity.com/gotchas-and-common-mistakes-in-go-golang/?ref=hackernoon.com)
- [Go Hacking.md](https://novemberde.github.io/golang/2021/04/05/Golang-HACKING.html)
- [ultimate-go](https://github.com/ultimate-go-korean/translation)
- [Golang과 Clean Architecture](https://blog.puppyloper.com/menus/Golang/articles/Golang%EA%B3%BC%20Clean%20Architecture)
- [Go error handling](https://dave.cheney.net/2016/04/27/dont-just-check-errors-handle-them-gracefully)
  - (번역) http://cloudrain21.com/golang-graceful-error-handling
- [Go Standard Layout](https://github.com/golang-standards/project-layout/blob/master/README_ko.md)
- http://www.dogfootlife.com/archives/452
- https://umi0410.github.io/blog/golang/go-mutex-semaphore/

---

# 다트 비동기

- 기초
  - 동기/비동기 차이
  - 호출 사례
  - 블록/논블록, 동기/비동기
  - 다트는 싱글 스레드 환경 (정확히는 싱글 isolate가 기본값이라는 것 같음)
- 사용법
  - Future로 리턴값 감싸기, 뒤에는 async 붙여주기
  - `Future<int> sum(int a, int b) async {}`
  - 호출 시 await 사용
  - `final result = await sum(1, 2)`
  - await 대신 then 도 사용 가능
- async vs isolate
  - isolate를 쓰면 스레드가 별개로 생성되서 동작한다고 한다 (병렬 동작 가능)
  - 이게 어떻게 구현되어있는거지?
    - 설계 자체를 스레드 기반이 아니라 isolate 기반으로 해서 이걸 여러개 만들 수 있게 했다. 대신 스레드처럼 서로 자원 공유하지 않고 독립적으로 구성된다
  - js와 같이 이벤트루프와 이벤트큐가 있다
- event loop
  - event queue
  - microtask queue
  - future가 completed 인 경우 microtask queue에 then 콜백이 들어간다. future.value, future.sync 인 경우 그렇다.
    - future value는 리턴값이 결과값이라 future 객체가 아니다
    - future sync는 동기적으로 실행 후 리턴값을 future.value로 받는다
- future와 함께 쓰는 함수
  - wait : 리스트로 함수를 받아서 모두 완료되면 리턴
  - then, whenComplete : 에러 발생 시 then은 실행안함
  - any : 성공하든 실패하든 먼저 끝난걸 리턴
- stream
  - future는 결과값을 모아서 보여주고
  - stream은 결과값이 생성중에도 계속 컨트롤 할 수 있다
- 호출 실패 되는 경우
  - 동기일때 비동기 호출 시 응답값이 필요할 때

## android

- flutter 설치, android studio 설치
- flutter 플러그인 설치
- https://flutter-ko.dev/docs/get-started/codelab
- 첫 실행 시 license 에러
  - android 설치 시 java도 설치하므로 java home을 따로 설치 안하고 sdk
    command-line tools를 설치한다.
  - https://www.androidhuman.com/2021-06-02-flutter_android_license_noclassdeffound
- flutter doctor

---

# Functional_Programming

불변성

#### 함수형 언어

함수형언어를 쓰면 코드 읽고 추론하기가 쉬워진다?

- https://www.youtube.com/watch?v=H6JxxWL6bJI

수학적이면 완성도가 높아지는 것 같다. 이런 점에서 함수형 표현을 쓰는게 좋은거 같다

#### haskell

- basic function
- head [2, 3, 4] -- 2, [2] -- 2
- tail [2, 3, 4] -- [3, 4], [2] -- []
- init [2, 3, 4] -- [2, 3], [2] -- []
- last [2, 3, 4] -- 4, [2] -- 2
- take 2 [2, 3, 4] -- [2, 3]
- drop 2 [2, 3, 4] -- [4]
- !!
- product
- ++
- reverse
- length
- function rule
- f a+b -- f(a) + b
- f a b -- f(x, y) -- not working -- using with currying
- f (a,b) -- f(a,b)
- f (a+b) -- f(a+b)
- f (g x) -- f(g(x))
- f x (g y) -- f(x g(y))
- f x _ g y -- f(x) _ g(y)

```
sum ns `div` length ns
= div (sum ns) (length ns)
```

- Currying
- `add :: Int -> (Int -> Int)` = `add :: Int -> Int -> Int`

#### First Object(Class) Citizen

#### High-order function

#### Pure function

#### Immutable

#### declarative

#### Currying

#### Memoization

#### Composition

#### Recursion

#### Monad

#### etc

모나드에서 한 함수의 출력이 다음의 입력이 되는 것은
[디미터 법칙](../About_Development#지금의 메소드 체이닝과 디미터 법칙의 차이)을 위반하는 전형적인 사례가 아닌가!?

고계함수는 독립적이다? 함수를 받아야하는 지점에서 이미 종속적인 것 아닌가?

클로저를 쓴 함수에서, 어떻게 외부함수가 클로저에 변수를 할당할 수 있는거지?

순수함수를 쓴다고 해서 스레드 세이프하지는 않은 것 같다

```
# 순수함수 아님
func PlusOne(i int) int {
    return i += 1
}
# 순수함수 맞음
func PlusOne(i int) int {
    return i + 1
}
```

여기서 i를 공유하면 값이 원하는 대로 나오지 않을 수 있다.

- 순수함수는 오로지 입력값에 의해서만 동작하므로 충돌 조건이 없다고 한다

그래서 불변 객체를 쓰고, 새로운 객체를 만들어서 해결하려고 한다
그렇다면 왜 순수함수가 중요할까?

1. 사이드 이펙트가 없다
2. 결정성이 있다 (= 멱등성이 있다)
3. 테스트가 쉽다

#### docker haskell

- docker-compose need start point
- Dockerfile need build image
- how to make easy build
- haskell init spent too long time but docker not executable..

---

# Javascript

## react function vs class

function 안에 function을 쓰면 렌더링 할 때 다시 렌더링해서 성능 저하 우려가 있다
`useCallback`이라는 함수를 쓰면 재렌더링을 막아준다.
근데 아예 밖으로 빼도 된다.

- https://stackoverflow.com/questions/46138145/functions-in-stateless-components
- useState, useEffect, useCallback 등이 지원된다

class component는 this나 props를 넘겨주는 작업이 있어서 거추장스럽다
기존에는 react의 lifecycle을 사용하려면 class를 써야했는데, hooks(useEffect
등)이 등장하면서 해결되었고, 함수형 컴포넌트를 권장하고 있다.

## javascript callback

콜백함수

- 함수의 호출 시점을 사용자가 아닌 프로그램으로(시스템에서) 결정하는 함수

클로저

- 자신을 호출한 함수 범위의 변수와 자신 내부의 지역변수를 모두 사용할 수 있는 상태
- 자신을 호출한 함수 범위의 변수를 내부에서 사용할 수 있다는 것이 포인트
- 호출 시의 컨텍스트를 저장하고 싶을 때 사용한다
- js에서 커링을 구현할 때 사용된다

컨텍스트

- global context, function context, eval context
- 실행 컨텍스트

Promise

- 콜백함수를 깔끔하게 표현하는 방식
- function().then().catch().then() 의 형식으로 사용한다
- then() 안에서

```
then(function(){

},

function(){

})
```

- 로 작성 시 첫번째 function은 성공했을 시 실행되고,
  두번째 function은 실패했을 시 실행되게 된다
- fulfill, pending 등의 상태가 있으며, 상태에 따라 실행 가능해진다
- promise 를 호출하려면 리턴이 promise 이거나 promise로 생성되어야 한다

에로우 표현법

- `=>` 로 표현해서 `function(){return}` 을 명시하지 않도록 해주는 표현법
- `var x = (y) => y*y;`
- this 는 호출된 스코프에서 상속받는다

#### 실행 컨텍스트 생성 시 렉시컬 스코프 내의 선언이 끌어올려 지는 게 호이스팅이다

["실행 컨텍스트 생성 시 렉시컬 스코프 내의 선언이 끌어올려 지는 게 호이스팅이다"](https://medium.com/@limsungmook/%EC%9E%90%EB%B0%94%EC%8A%A4%ED%81%AC%EB%A6%BD%ED%8A%B8%EB%8A%94-%EC%99%9C-%ED%94%84%EB%A1%9C%ED%86%A0%ED%83%80%EC%9E%85%EC%9D%84-%EC%84%A0%ED%83%9D%ED%96%88%EC%9D%84%EA%B9%8C-997f985adb42#:~:text=%EC%8B%A4%ED%96%89%20%EC%BB%A8%ED%85%8D%EC%8A%A4%ED%8A%B8%20%EC%83%9D%EC%84%B1%20%EC%8B%9C%20%EB%A0%89%EC%8B%9C%EC%BB%AC%20%EC%8A%A4%EC%BD%94%ED%94%84%20%EB%82%B4%EC%9D%98%20%EC%84%A0%EC%96%B8%EC%9D%B4%20%EB%81%8C%EC%96%B4%EC%98%AC%EB%A0%A4%20%EC%A7%80%EB%8A%94%20%EA%B2%8C%20%ED%98%B8%EC%9D%B4%EC%8A%A4%ED%8C%85%EC%9D%B4%EB%8B%A4%27%EB%9E%80)

#### 'int' is not an object, 'Integer' is.

[파이썬 3에는 오버플로우가 없다?](t.ly/flKE)

## object

- first citizen function
  - callable like value
- value != object?
- class != object?
- int
  - int in c, int size is 4bytes = 2^32, it is fix.
- (Data) types
- int is class? types?
- type != object?

## C++ 50 계명 - 이것만은 기억하자.

[HAMA 블로그](https://hamait.tistory.com/1043?category=76104)

#### generic

c++ 템플릿
c# 제네릭

타입 고정을 하는 강타입 언어에서 여러 타입을 허용하게 하고 싶을 때 오버로딩을
통해 여러 함수를 만들어야 하는데 그렇기 되면 중복이 많아지므로 여러 타입을
받는 일반 클래스, 함수를 만드는 방식

정적 형지정을 동적 형언어처럼 쓰려고 만든건가 싶다

#### typescript

한 파일 안에 타입을 적어놓음으로써 변수 타입 확인을 쉽게 할 수 있다?
파일이 필요한 내용만 최소한 있는 것이 좋을까
관련 내용은 참조할 수 있게 같이 있는게 좋을까

#### delegate

- 메소드와 동일한 타입의 델리게이트를 만든다 (매개변수, 리턴타입)
  - 제네릭(템플릿)을 이용해서 타입 일반화를 할 수 있다
- 콜백함수? 클로저 같은 느낌인가
- 클로저를 이용해서 커링 함수 만드는 것과 비슷하게 쓰인다
  - C#에서 람다나 클로저를 구현할 때 delegate를 이용해서 구현한다
- += -= 을 이용해서 함수를 연결 시킬 수 있다

#### C# linq

- SQL문처럼 C# 안에서 쿼리를 할 수 있는 느낌인데,
  선언형으로 호출하는 형식이라 C# 의 함수 구현체 같은 느낌이 된다.

#### 데이터 타입을 명시하는 것의 메리트

- 사전 체크를 안해도 항상 그 형태가 온다는 것을 보장해준다
- 개발자의 실수를 개발 단계에서 줄여준다.

## code

- 코드만으로 얘기할 수 있도록 보기 좋은 코드
- 문서화는 중요하다 코드만 봐도 되게 하면 더 좋겠지만
- 주석 대신 프로그램만 읽어서 이해가 되도록
  - 하지만 주석은 필요하다
- 직관적으로 쓴다
- 코드가 간결해야 한다
- 클린코드를 지향하는 이유는 모든 서비스는 단번에 완성도를 100으로 만들 수 없고 유지보수와 기능추가가 반드시 필요하기 때문에 이를 편하게 하기 위함이다.

#### 함수를 거쳐서 호출하는 것과 바로 호출하는 것 속도 차이 비교

python

- 10000회 수행 시
- 함수를 타면 3ms,
- 함수를 안타면 2ms,
- 분기를 안타면 1ms,

1000000회 수행 시

- 함수를 타면 140ms,
- 함수를 타는데 할당 없이 바로 호출하면 130ms,
- 함수를 안타면 60ms,
- 분기를 안타면 40~80ms

golang

- 1000000회 수행 시
- 함수를 타면 0.46ms,

#### when useful pointer?

- 큰 자료형을 옮길 때 객체를 넘기는 것보다 메모리 참조하도록 하는게 가볍다
- 메모리에 직접 접근해서 작업할 필요가 있는 경우가 있다
- 포인터에 직접 접근하여 데이터를 바꾸는 방식은 변수를 처음 할당만 하고 바꾸지 않는 함수형 프로그래밍 관점에서는 사이드이펙트가 큰 안좋은 방식이 아닌가? 함수형언어에서는 포인터가 없나?
  - 함수형 언어는 불변성을 이용하는 것이고, 포인터는 포인터대로의 용도가 있다
  - 트레이드 오프지, 어느 하나가 우수한 것이 아니다
  - 포인터를 이용해서도 동시성을 구현해서 잘 이용한다

---

# Kotlin
#### 프로젝트 세팅
- intellij 에서 gradle로 빌드 되도록 설정하고
	- Could not open init generic class cache for initialization script '/private/var/folders/g8/hj_c0h5s1115b2xzx8lp51k40000gn/T/wrapper_init5.gradle' (/Users/sh.noh/.gradle/caches/7.1/scripts/3gbaaj94u7x9bvfwci9yyov49).
       > BUG! exception in phase 'semantic analysis' in source unit '_BuildScript_'
	- java 1.8로 변경
	- gradlew 생김
- kotlin autocomplete 되도록 해야한다
	- 위 작업이 되니 autocomplete도 된다

#### 문법
- 코틀린에서 default 값이 final인 이유
	- 상속을 잘 쓰기가 어렵다. 그래서 상속을 쓰려면 신경쓰고 써라
	- 상속에서 사용하는 오버라이딩, 오버라이딩이 가능한 메소드는 상황에 따라 다르게 구현할 수 있음을 자세히 안내해줘야한다.
	- https://cchcc.github.io/blog/Kotlin-%EB%94%94%ED%8F%B4%ED%8A%B8%EA%B0%80-final%EC%9D%B8-%EC%9D%B4%EC%9C%A0/
	- 다른 라이브러리 사용을 위해 all open을 해줘야할 상황이 있는데, 이를 위한 플러그인 제공해준다.
- val (value) 상수, var(variable) 변수
- when 
- class를 상속하려면 클래스 앞에 open 을 적어준 것만 된다
	- 아니면 abstract, interface를 만들어서 쓴다
	- abstract를 갖다 쓰는건 구현
	- interface를 갖다 쓰는것도 구현인가..
	- 상속은 안쓰는게 좋다는 흐름이 있었는데 코틀린에서 상속은 기본적으로 막혀있고 open을 해줘야한다
	- abstract, interface가 비슷해보이는데
	- abstract는 한 클래스에 하나만 할당 가능하고, interface는 여러개 할당 가능하긴 한다
	- [x] abstract를 쓰는건 구현이 아니라 상속인가.. abstract에서 선언한 것을 반드시 구현해야하는데 ✅ 2026-06-24
		- 놀랍게도 둘 다
- ?, ?., !!, ?:
- listOf, mutableListOf, mapOf, setOf
- data class
	- toString, equals, copy 등의 함수를 기본으로 만들어줌
	- val (title, url) = site1 이런식 사용가능
- sealed class
- void 대신 Unit


# rlqhs
## 기본

#### 개발자의 기본은 어떤 것이 있을까

주호민의 위펄래쉬를 보면 정말로 기본이 안된 만화들이 나온다
주호민작가가 말하는 만화의 기본은 말풍선, 폰트, 정렬, 채색, 스토리텔링, 연출 등인데 가독성을 위한 부분이다.
어떤식으로 연출하느냐에 대한 세부가 아니고 독자가 알아볼 수 있나 없냐의 부분만 얘기해주는데 정말 응모자의 고유영역은 안건들이고 잘 설명한다
기존의 만화에서 사용되던 관용표현을 쓰는 것을 기반에 두지만 하나씩 변화하는 것을 좋게 보는 점도 있다.
말풍선의 위치는 독자들이 원래 읽는 방식대로 하는 걸로 하는게 맞고 바뀌면 안좋다는 부분 공감.
독자의 시점에서 어떻게 보는지를 생각한다.

개발자의 기본은 어떤 것이 있을까
개발단.
개발된 프로그램의 독자는 유저
코드단.
코드의 독자는 개발자
개발자들이 공통으로 생각하는대로 코드를 짜면 코드 이해하기 좋을 것이다

#### 기본이란 무엇인가

대학 커리큘럼?
사람들이 자주 쓰는 것들?
제작자의 가이드?
기술의 기반과 역사?
의도
혼합된 개념을 이루는 단일 개념

프로운동선수는 프로데뷔무대에서 기라성같은 선수들과 비슷한 퀄리티를 가진 채로 무대에 선다

개발자는?

#### 가방의 본질은 수납

수납하기 위해 만들어졌다

개발자는? 컴퓨터는?
컴퓨터는 계산을 위해 만들어졌다. 인간이 귀찮게 안해도 되도록
개발자는 소프트웨어를 만드는 사람
인간이 귀찮게 안해도 되도록 컴퓨터가 일하도록 만드는 프로그램을 만드는 사람
소프트웨어란

처음 만들어진 소프트웨어는 수학문제를 풀기위한 것
문서 작업용으로 많이 쓰였었고
지금은 여러 물리적 공간을 연결해서 접근이 쉽게 해준다(배민, 우버)
공간, 시간의 제약을 줄이는 것에 뛰어나다(인터넷 예약)
계산을 빨리 해준다(머신러닝)

중요할 때 이상동작 하지 않는 신뢰성, 안정성
고장나면 바로 교체할 수 있는 모듈화
망치에 고무를 둘러서 사용성을 증가시키는 것


#### 피드백을 해달라고 할 때 해줄 수 있는 여유

주니어가 도메인에 대한 정보, 업무 노하우, 관련지식, 여태의 경험을 공유해달라고 할 때
딱 정리해서 알려줄 수 있도록 하면 좋겠다

#### 개발자는 이직을 하면 그 빈자리가 큰 구멍이 될까 아니면 누군가 대체할 수 있을까

내가 없으면 안돌아가도 문제고
누구나 나를 대체할 수 있어도 문제다

사람이 100% 대체되는 것은 불가능 하지만.

Geeknews에서 나를 대체 가능하게끔 일을 하자는 글을 봤는데 아주 마음에 들었다.
내 지식을 문서화하고, 내 경험을 다른 사람과 나눔으로써 나에게도 객관적인 지식이
쌓이고, 회사에도 객관적인 지식이 쌓인다는 태도였다.

- https://news.hada.io/topic?id=4442&utm_source=weekly&utm_medium=email&utm_campaign=202125

#### 작업 하다가 쉬고 싶을 때 집중력이 높은 상태에서 깨지는 것이 안좋지만,

고장 난 테스트를 작성해서 다시 돌아 왔을 때 시작지점이 되게 할 수 있겠다

#### 데이터 엔지니어도 재밌겠다

데이터 관련 작업을 취미로 해보자

데이터는 계속 쌓이는 거라서 데이터 없는 작업을 해볼까 생각해봤지만 수파리를 내가
의미있게 생각한다면 처음의 쌓는 과정이 필요한 것은 거부할 수 없다.
즉, 데이터는 필요하다. 그리고 그 쌓은 데이터를 파하는 작업도 할 수 있으니 데이터
관련 작업은 재밌는 작업이 될 것이다.
쌓아두는 것보다 나눠주는 것을 더 좋아하려고 했으나 나눠주려면 쌓아야 하는 것도
있다.
쌓는 그 자체가 목적이 아니라 그 다음을 위해 쌓아야 한다.

정보를 기반으로 가설을 세우고, 검증하고. 피드백을 혼자서 만들어 낼 수 있다?

#### 개발 대회 입상

경력 개발자는 대학생들 대회에서 입상을 할 수 있을까? 글쎄,
입상을 한 사람은 입사 후에도 개발을 잘할까? 글쎄,
근데 그럼에도 한 영역에서 자신만의 접근법을 가지고 훌륭한 결과물을 만들어냈으면
그 접근하는 능력으로 개발도 잘 할 수 있다.


#### 블록체인 회사에 들어가서 일을 하게 되면

관리보다 코어 프로그램을 발전시키기 위한 개발을 하게 될텐데
내가 아는 지식으로 기존의 프로그램보다 더 나은 알고리즘을 만들 수 있을까?
수학적인 지식 없이?
블록체인에서 자원을 얻어가는 것만을 방지하기 위해(자발적인 참여를 위해) 코인같은 보상이 나오게 되었는데
보상 대신 다른 방법이 없을까?

#### 30살까지 프로그래머로서 달성하고 싶은 것들

오타니의 8개 구단 드래프트 1순위와 같은 추상레벨로

- 나는 오타니 만다라트에서 구체적이고 명확한 목표에 끌렸었다
  논리력, 연상력, 기초, 깊이를 어떤 목표설정을 할 수 있을까

프로그래머의 가치를 소프트웨어의 가치와 접목시킬 수 있을까


#### 개발자는 멋진 직업이다

코드를 어떻게 짜면 좋을지에 대한 추상적인 탐구로 코드의 질을 높일 수 있다
하지만 실제 코드를 짜면서 그것이 모두 되지 않는다는 것 또한 실전에서 바로 느낄 수 있다
이상적인 그림도 크게 그릴 수 있고
현실적인 경험도 할 수 있는,
책을 통해 발전 가능하지만 책에만 갇혀있지 않는 실존적인 직업임이 멋지다.

다른 개발자의 후기나 경험담이 인터넷에 자료가 많다
나도 잘 공유해야지

#### 음악이나 수영 등 각 분야에서

잘못 습관을 들인 경력자보다 생초짜를 새로 가르치는게 쉽다고 한다.
나는 야생의 개발자에 속하는데 잘못된 습관 때문에 다른 사람에게 피해를 안줬으면 좋겠다

#### 개발자가 게임의 테마와 진행방식, 어떤 점에 중점을 줄지 생각하지 않고 기획자가 하게 된다

그러면 개발자의 역할은 무엇일까
개발과 기획을 나누는게 맞을까, 큰 서비스를 할 때는 나뉘게 되겠지만 개발자가 기획을 하지 못하는 것은 아니다
엔지니어의 영역

구현하려는 것을 깔끔하게 구현하기 - 여기서 개발자의 의견이 더해질수는 있지만 메인은 아니다
구현한 것이 오류를 일으키지 않게 하기

사람과 기계를 연결하는 일
기계 - 컴퓨터 - OS - 작업환경
사람이 할 수 있는 것을 쉽게 하게 해주는 일
사람이 할 수 없는 것을 하게 해주는 일

주고 싶은 가치는 따로 있을 것 같다
사람의 편의, 효율을 늘리는 것
효율을 크게 늘릴수록 좋은 소프트웨어인가?

전체 소프트웨어 레벨에서는 효율성 증가를 목적으로 두고 각 소프트웨어는 각 기계처럼 각자의 목표가 있겠다
하나의 소프트웨어는 하나의 기계와 같다
식기세척기는 식기를 잘 세척하는 것이 목표다
앨런튜링
리누스토발즈
리차드스톨먼

소프트웨어는 커널, OS, 프로그래밍 언어, 화면에 종속된다 + 네트워크 + 사용하는 서비스 + api

#### Is developer an engineer?

[[Creator#예술가와 엔지니어의 차이]]

- 실제 문제를 해결해야 한다

구글 엔지니어가 일하는 법 이라는 책에 우리는 software engineer라고 이야기하고 있다.
그리고 이건 개발을 포함하는 큰 범주의 개념이라고 이야기한다.

#### 한 곳만 깊게 파는 개발자와 넓고 얕게 파는 개발자에 대하여

예술적으로 소프트웨어를 만들고 싶은 개발자와 공학적으로 소프트웨어를 만드는 개발자

#### 스페셜리스트, 제네럴리스트

한 도메인에 오래 있어서 전문가가 되는거라면 나는 전문가가 안되겠다.
한 분야의 스페셜리스트보다는 제네럴리스트가 되겠다.
예전부터 스페셜리스트, 제네럴리스트에 대한 얘기는 있었는데 도메인에 묶인
전문가의 얘기를 듣고 그럴싸하게 생각해버렸다

어디에 둬도 애매한 사람이 아니라 어디에 둬도 잘하는 사람이 되야겠다

#### 넓게 두루두루 하려는 개발자 vs 한 곳만 깊게 파는 개발자

백엔드도 제대로 못하면서 이것 저것 다 하려고 한다 vs 여러 분야를 다 내가
신경쓰고 싶다
풀스택 개발자를 말도 안되는 것이라고 한다
백엔드와 프론트엔드만 하는 사람들보다 못하는 이도 저도 안되는 사람이라고 한다
엉성하다고 한다
기획자와 개발자를 나눔으로써 더 큰 소프트웨어가 된단다
좁은 곳에 집중해야 깊게 팔 수 있단다

개발자가 제품에도 신경을 써야 한다
코딩만 하면 안된다고 한다

그러면 기획자와 개발자는 나눠도 되고 코딩과 일련의 작업은 나누면 안되는 것인가?
그럴리가 없다

T자 커리어가 개발자들 사이에서 나오고 있다. 깊이 하나를 박아놓고 양 옆도 넓히는
것
좁고 깊은 것이 효율적이라는 일련의 공감대가 있기 때문에 이런 이야기가 나온
것이겠지
좁게 깊게 파되, 넓이도 가져갈 수 있는 방법은?

좁은 영역이라는 것의 경계는?
글씨를 잘 써서 글씨만 대신 써주는 사람이 있다고 한다
사람은 경계가 없고 모두 개별적으로 인식해야 할 것 같다

말을 아끼는 것이 좋다고 생각했었는데 자기 어필은 해야 할 것 같다
아는 것을 떠벌리고 싶진 않은데 내가 할 수 있는 것은 알려야 한다

원하는 것이 있을 때 정확히 원하는 것을 얻지 못할 때 타협하는 것이
도망치는 것이 아니라 쫓을 수 없는 완벽이라는 지향점을 놓아주는 것이어야 한다.

현재에 충실하되, 미래를 대비

#### 다음 세대는 모두가 프로그래밍을 할 수 있는 세대가 될 것이다.

그렇다면 직업적 프로그래머와 그들과의 차이점은 무엇이 될 수 있을까
원하는 프로그램을 구상하고 구현하는 것은 코딩교육과 노코드 프레임워크로 어느정도 구현할 수 있을 것이다 (물론 더 나은 교육이 나올 수 있지만)
대규모 엔터프라이즈는 개개인이 접근할 수 없으니 이 영역만 남게 될까?
퀄리티의 차이를 논할 수는 없을 것이다.
프레임워크가 발전하면서 오히려 더 깔끔한 코드가 나올 수도 있기 때문에.

#### 프로그래머라고 이야기하면 수학 잘한다고 생각하는 경우가 있는데
수학은 전혀 못하지만 컴퓨터를 좋아하면 프로그래머가 될 수 있는 것 같다
컴퓨터에서 뭔가를 내가 만들어 동작시킨다는 것이 재밌기 때문이다

#### 페어 프로그래밍
- 짝 코딩을 하면 딴짓을 못하기 때문에 하루 8시간 중 7시간을 코딩과 업무 분석에 집중할 수 있었다.
- 핵심은 쉬지 않고 계속 말을 하는 것. 심지어`int i = 0`이런 걸 쓸 때에도 계속 말하는 것이 핵심이다. 
- 그냥 코딩만 해서는 의도 전달 효율이 매우 낮다. 말하면서 타이핑해야 하고 설명하면서 코딩해야 한다.
- 짝에게 계속 생각을 노출해야 한다.

#### 이미 나와있는 기술은 써먹으면 된다
- 근데 FC의 기술은 분석하고자 한다
- 분류가 다른가? FC를 분석하려는 목적, 종착지는 어디인가
- 써먹기 위해 분석이 필요한데, 이 FC 분석은 클론코딩을 하고 거기에 개선을 하기 위해서였다

#### 리눅스라는 운영체제가 공개되어 있는 상황에서

os를 바닥부터 만들필요없이 원하는 부분만 바꿔서 자신의 시스템에 도입하면 된다  
os 에서 한단계 추상화가 생긴것이다  
리눅스를 쓰고 싶지 않아하는 사람들도 있을 것이기에 리눅스를 보고 그것과 다른 무엇인가를 만들 수 있다  
그렇다고 해도 그것은 리눅스가 공개되어있기에 가능한 것이다  
이렇게 한 분야의 추상화 단계를 높이는 작업물을 만들어낸다면 세상의 발전에 기여하는 것이 되는 것 같다

#### 개발자는 다른사람이 읽기 쉽도록 코드를 짜야하고

비슷한 컨벤션 속에서 산다  
같아지기 위해 노력하는 것처럼도 느껴진다  
나만의 개성과 느낌을 살리려면 어떤 포인트를 살릴 수 있을까  
기술직은 예술적이면 안되나?  
art of programming 의 목차를 보자
목차만 봤을 때는 컴공입문공학서적같다
해커와 화가나 임백준님의 글을 다시 보자
#behavior

소프트웨어는 객체로 이루어진다

소프트웨어는 객체로 남아있어도 되는 것인가?
객체가 주체가 되려면 어떻게 해야하나. 인공지능을 가지고 스스로 뭔가를 하면 주체가 되겠지..

#### 같이 일하고 싶은 개발자
- 사람을 잘 이해하는 개발자
- 배움을 계속 하는 사람
- 대화가 잘되는 사람
- 문제해결을 잘하는 사람
- 긍정적인 사람(건강한 사람)
- 다른 영역도 잘 이해하는 사람
- 읽기 좋은 코드를 쓰는 사람
- 서비스에 애착이 있는 사람
- 코드에 이유가 있는 사람

#### 같이 일하고 싶은 개발자

예)
신뢰를 잃지 않기
나를 신뢰하는 거래처를 스무 군데 이상 발굴한다
고객이 평가하는 신용 평가에서 A 등급을 획득한다
주어진 업무를 데드라인 1시간 전까지 마무리한다, 미팅 시간 10분 전에 참석한다

지배가치 : 같이 일하고 싶은 개발자
장기 목표 :
중간 목표 :
세분화 :
일을 하기 전 계획을 세우고 일을 하고 나서 돌아보는 작업을 꼭 하고 싶다
-> 캘린더에 작업을 작성하고
-> 작업 내용을 공유한다
근데 업무가 딱 끝나는 경우는 없고 여러번 봐야한다

#### 코드 줄 수가 적을수록 관리할 포인트가 줄어든다

1000페이지의 코드보다는 100페이지의 코드가 관리하기 쉽다
하지만 압축적이고 은밀한 코드를 남발하는 것보다는 풀어 쓰는 편이 낫다
추상화를 잘 쓰면 좋지만 난독화가 되지 않아야 한다
의미가 감추어지면 안된다
추상화 속에 전제조건이나 종속성이 숨을 수 있겠다
테스트코드를 먼저 적고 테스트 코드만 통과할 정도의 함수만 작성하고 문제가 생기면
추가하는 방식으로 한다

#### 다양하지만 넘치지 않는 함수

다양한 케이스를 커버할 정도로 추상화시켜야 하지만 요구받지 않은 사항까지
예상해서 만들면 안된다

한 함수가 여러 상황은 커버하지만
당장은 필요없는 함수는 만들 필요 없다라고 하면 좀 쉽네

제네릭 프로그래밍과 정적 타입 언어가 동적 언어와 비슷한 걸 하려는 것 같다

#### 세부적인 개발

예를들어 ejs에서 html로 렌더링 하는 방법 같은 것은 아주 구체적인 부분이지만 딱
그 영역에만 쓰이고, 기억에서도 금방 사라진다.
그래서 구체적인 개발은 하다보면 되는거고 구조를 생각하는게 더 낫겠다고 생각해서
지금의 공부를 하게 되었는데,

이는 경험을 무시하는 것이 되었다.
경험이라는 것이 그 분야를 익히는데에 성장을 많이 시켜주는데 세부적인 것은 까먹더라도 뭔가 남는다.

한 곳을 깊게 파면 경험이 남는다
근데 그 경험을 잘 남기는 방법도 생각해야겠다. 그냥 구현에 급급하면 경험마저 날아간다.

#### 작업 처리라는게 이전에 8시간 만에 되었다고 다음에도 8시간에 되는 것이 아니다

7시간 동안 생각하다가 1시간만에 구현되도 8시간이고, 1시간 생각 후 2시간 동안
구현하다가 망해서 다시 3시간 생각하고 3시간 구현을 다시 해야 할 수도 있다.

업무에 분명히 데드라인이 있으면 해결의지가 강해져서 완수될 가능성은 높아지지만
안풀려서 데드라인 앞에서 급하게 정리한다고 적당히 수습해야 할 때도 있다

적당히 수습을 잘하는 것이 능력일까? 데드라인을 잘 설정하는 것이 능력일까?
둘 다 능력이 아니고 맞춰나가는 것이다.

마무리는 없으니 짧은 단계를 순환시켜서 계속 발전시키는 방향으로 가면 좋겠다

공수에 맞추지 말고 사이클 마감 시간의 기준으로 설정하면 되겠다
8시간 공수면 한 사이클에 끝날수도 있고 3 사이클을 돌릴 수도 있고.

일정 산출 기준을 이전 작업으로 잡고 할 수도, 내 기준으로 할 수도.

#### 피드백 소프트웨어

api 서버에서는 원하는 요청에 대해 기대하는 결과값을 설정해두고, 피드백 소프트웨어에서 확인하여 원하는 결과값이 안나오면 조절해주는 방식을 구현해보자

#### 월간윤종신

나만의 소프트웨어도 월(년)마다 내도록 계획하고만 있다

#### 프로그래머의 취미를 프로그래밍으로 하는 것에 대하여

프로그래머는 개발하는 것을 재밌어 해서 일 외에도 개인적으로 프로젝트를 하곤 한다

신입으로 들어갔을 때 회사의 스택에 빨리 적응하기 위해 집에서 공부를 하는 경우도 있다

하루의 대부분을 하나의 작업을 계속 하는 것이 다소 답답하게 느껴진다
공간의 분리처럼 일과 생활의 분리, 관심사의 분리가 가져오는 장점이 있을 것이고,
하나에만 집중함으로써 깊게 파고드는 것의 장점도 있을 것이다

좋아하면 하게되고 하다보면 새로운 것을 알게되고, 더 깊게 알게 되고, 알게 된 것들을 내 방식대로 바꿔보기도 하고, 새로운 것을 만들어 보기도 한다

퇴근 후에 개발을 하지 않아도 모든 경험이 개발과 연관될 수 있으니까 쫓길 필요 없다. 단지 생각난 것을 개발로 바로 나타내고 싶을 때 바로 접근할 수 있도록 해야겠다

삶과 개발이 나란히 있는 삶이 되어, 무엇을 하든 상관 없어지는 경지가 되면 좋겠다

#### 단순한 것을 연결하는 것이 우아하다

유닉스의 철학처럼 단순한 것들을 연결(파이프)하여 복잡한 것을 구현하는게 우아하다
특정한 상황을 위한 복잡한 것을 만들어내는 것은 우아하지 않다
그래서 코드짤때 너무 한 작업이 커지면 찝찝해졌던 것이다.

#### 데이터베이스 정규화

검색이 쉽도록 정규화를 하는 방식이 정리되어있는 컨벤션이 있다

#### 어떻게 하면 서비스하기 좋은 소스를 작성할 수 있을까

npm 에 올라가 있는 라이브러리들을 참고해서 사용하기 좋은 코드형태가 있을지 확인해봐야겠다
종류가 다양하게 있을 것이긴 하다
- golang 라이브러리 참고
- axios

#### 키네시스
- 파티션은 나누고 청크를 천개로 하면 좋을까?
- 지금 입력 실패하면 재시도 하나?
- 근데 처음에 시도했던게 파티션을 나눈 건데, 이건 on demand의 용량을 초과해서 그런가? 각 메시지의 크기가 커서 그런가?
- 키네시스가 입력받을 수 있을 때 입력하게 할 수 있을까?
- 업데이트 실패 시 다시 시도할 수 있는 상황
- 발송완료 상태로 업데이트가 안됐으면 다시 검색할 때 걸리나?


## 개발

#### 가려움을 해결한 방법 1

프로그램이 세이프티하게 돌아갈 수 있느냐에 대한 확신이 없었다
분명히 동작을 하다가 안전하지 않은 상황이 닥칠 것 같다는 불안감이 있었다
그리고 프로그램이 깔끔하게 잘 짜졌다는 생각이 전혀 들지 않았다
이런 문제들이 계속 나를 압박하고 있을 때…
리팩토링을 다시 생각하게 되었고,
안전에 대한 부분은 문제가 될만한 부분들을 예측해서 에러가 발생하게 되면 초기상태로
최대한 돌리는 방식으로 프로그램을 수정하기로 했다.
일단 해야될 것들을 다 작성한 후, 리팩토링을 지속적으로 해서 더 나은 프로그램을 만들어야 한다
한번에 작성되는 프로그램은 없는 것 같다
기존 프로그램은 동작 중 에러가 발생할 경우 초기상태로 되돌리는 코드가 있었으며,
동작 전에도 위치를 확인함으로써 제품의 불량이 나는 것을 최우선적으로 막은 것 같다
이를 계속 신경써야 하고, 리팩토링도 열심히 해야한다.

#### develop

- 어떻게 구동되는지
- 어떻게 효율화할건지
- 어떻게 보기 좋게할건지
- 어떻게 피드백이 잘 되게 할건지

#### 개발을 하는 경우

일단 재밌어 보이면 해보는 경우
목차화를 해서 전체 흐름을 잡고 해보는 경우
해야할 목표가 있어서 그것을 해야할 경우
문제해결을 위해 문제정의를 하고 처리하는 경우

#### Safety programming

- Inner network only is safe? Every service has lots problem
- And it has used to user and responsive complain
- After that. Service is better than previous one.
- How to make program to same as it.
- Only accept have a certificate paper user system. Is it security?

[[Coding]]

#### 테스트 케이스를 처음부터 최대한 적으려다 포모도로 프로젝트가 망했다.

필요한 기능을 확인하는 용도로 먼저 쓰고, 살을 붙여 나가는 방식으로 하자

함수는 하나의 동작
클래스는 하나의 변경 이유를 가진 객체
폴더는 하나의 의미
프로젝트는 하나의 목표

## 글쓰기

#### 프로그래밍과 [[글쓰기]]의 상관관계

코드를 읽는 것은 책을 읽는 것과 비슷한 것 같다. 한 줄 씩 읽다보면 내용이 보인다
그런데 요즘의 프로그래밍 흐름은 책 읽는 방식과 달라지고 있다. 함수형
프로그래밍의 대두와 객체지향형 프로그램에서 부터 시작된 코드의 클래스화, 모듈화,
소형화가 코드의 가독성을 좋게 해주고 유지보수에 이점이 있다고 받아들여지고 있다

프로그래밍을 문학적으로 표현하면 위험하다
평소에 사람들이 느끼지만 언어로 표현하지 못했던 것을 작가의 특별한 언어로 그것을 떠올리게 해주는 것이 내가 좋아하는 문학적 표현인데, 이런 문학적 표현이라면 코드를 읽으면 뭔지 느낄 수 있어서 괜찮겠다 싶기도 하다. 이 문학적 표현은 현학적 표현은 아니니까

이걸 생각하다보니 예술, 문학이 관찰과 발견의 기능을 할 때가 좋은 것 같다. 예술의 목적이 이것뿐인건 아니지만 일단 이런 발견의 순간은 대체로 짜릿했던 것 같다.

#### Refactoring is like a revision

#### program is different with journaling

program haven't finish, journaling is.
so program is need refactoring anytime.
it is no defeat. it is strength.

#### 코드는 절차지향에서 객체지향으로 오면서 책과 쓰이는 방식이 달라졌지만

읽기 좋아야 한다는 점은 여전히 중요한 가치다

읽기 좋은 코드는 책처럼 쓰여진 코드가 아닐까
객체화 된 코드를 어떻게 책처럼 읽히도록 할 수 있을까

코드는 파일, 폴더, 프로젝트의 구조로 되어있다
참조해야 되는 객체가 있는 파일은 같은 폴더에 있을 수도, 외부에 있을 수도 있다

#### 인쇄를 통해 정보를 많은 사람이 전달 받을 수 있게 됐다

그리고 웹을 통해 더 많은 전달

#### 문맥

문맥을 알아야 내용을 잘 이해하는 것은 코드나, 언어나 마찬가지인데, 어떻게 하면 문맥을 잘 공유할 수 있을까?

#### 글쓰기 가이드

개발자를 위한 글쓰기 가이드 목차 체크리스트로 활용

명확성 간결성 일관성

독자를 정한다  
깊이 조절  
어조 분위기  
주제  
문서의 종류

#### 퇴고의 끝, 출판의 시작

창작을 할 때도 퇴고를 하다가 계속 할 수는 없고 출판을 해야하는 순간이 있다
하루키는 출판이 되면 이제 더 바꾸고 싶어도 독자에게 넘긴다고 한다

개발할 때도 설계 단계에서 처음에 생각난 것에서 살을 붙이는 것을 전제로 하더라도
처음 생각난걸로 바로 시작하기 보다 설계를 좀 더 다듬고 시작하려고 한다
근데 아무리 좋은 설계도 수정할 부분이 생기기 마련이라 애자일이 요즘 방식으로 쓰이고 있다.
그렇다고 최초 설계를 짧게 가져가고 바로 시작하는 것도 다소 아쉬운 부분이 있는데,
최초 설계의 기간을 어느정도로 잡는게 좋을까
하다보면 좋은게 생각날 수 있음은 분명하지만, 방향설정은 필요한가
이번 개발에서 메시지, 메시지 히스토리를 구상한 것 자체가 의미 있는 것이었나, 그 세부 컬럼도 오래 생각한 것이 도움이 되었나?
얼마나 생각하고 시작해야 하나

생각은 하루를 넘기지 않는게 좋지 않을까

하루가 중요한건 아니긴 함

쭉 나열해서 일어날 상황을 그려보는 작업은 필요할 듯

#### 개발하면서 생길 수 있는 미래를 구축하는 문학

짜여진 틀에 맞추는 것에 대한

의문문으로 책을 전체로 해서

억지인 부분이 있지만
그래도 내가 꺼내놓지 못할 것들을 꺼내도록 도와주는 장치로 틀을 이용하는 점을 부각
틀이 책에서 목차의 역할이라고 볼 수도 있다
목차를 상정해놓고 글을 쓰면 흐름이 잡힐 수 있다
정해진 내용만 쓰는게 아니라, 이렇게 정해놓지 않았으면 꺼내지 못했을 이야기를 꺼낼 수 있도록 끌어내주는 역할

기획과 개발에 대해 이런식으로 스토리텔링하는 것들은 있었다
#todo




## Regacy

#### 기존 리소스 활용 최대화

프로젝트 관리 툴 있다
고객 관리 대시보드 있다
회사 직원 관리 대시보드 있다
깃헙 관리 대시보드 있다
프로젝트들을 관리하는 대시보드도 있다

프로젝트를 하면서 쌓인 리소스를 활용하고 싶다
메타 프로젝트 관리 툴도 분명 있을 것이다
근데 없다. 잘 안찾아진다
소스코드도 활용하고, 서비스로 만들어진 것도 다시 활용할 수 있고
기존 서비스에 접근해서 쓸 수도 있고
간단한 함수를 가져와서 쓸 수도 있고
설정파일 가져와 쓸 수 있고
컨테이너 이미지 가져와 쓸 수 있고

#### 레거시의 가치, 소중함과 한계

개발자는 방금 작성한 코드도 모두 레거시로 느껴진다

기존의 프로그램을 개선하는 것보다 아예 새로 짜는 것을 좋아한다
하지만 새로 짜는 것이 기존 코드를 넘어서기는 아주 힘든 일이 될 수도 있다
새로 짜는 것은 자기 마음껏 할 수 있는 부분이 늘지만 기존의 문제 해결을 모두
따라가야 하는 작업량의 압박도 있다.
모든 것을 새로 시작하는 것은 깔끔하고, 얽매는 것도 없어 마음이 편하다는 밝은
면이 있지만, 또 다른 레거시를 쌓는 작업이 될 수 있다.

레거시는 계속 쌓이게 되고, 그래서 처음부터 클린 코드를 염두에 두고 짜는 것이
좋은 소프트웨어를 위해서는 필요하다.

소프트웨어 개발에서 프로그래밍은 여러 축 중 한 축이고 코딩은 프로그래밍의 한 축이다
코딩이 프로그래밍의 전부는 아니지만 중요한 부분이고, 잘해야 되는 부분이다.
코더라고 비난하기도 하지만 코딩이라도 잘하는 사람이 더러운 코드를 짜는
아키텍처보다는 나을 수도 있겠다
코딩에만 몰두하고 디자인에는 신경 안쓰는 것도 문제지만 코드를 쉽게 생각하고,
코드도 못짜면서 다른 부분을 하려고 하냐고 하는 것은 개발에 대한 회의를 일으킨다

#### original program vs new program

어떤 것을 위해 프로그램이 만들어지면 그것에서 더 필요한 기능을 느끼고 새로
기능을 추가하여 프로그램을 만들어 기존 프로그램보다 매력적이게 된 프로그램이
있고
원래 프로그램이 믹강한 기술을 가지고 있어 새로 생긴 것들이 영향력을 못 일으키는
경우도 있다.

전자인 경우에서 새로운 기능을 가진 프로그램을 어떻게 찾고 어떻게 기능을 써볼 수
있을까? 계속 모니터링 할 수도 없는 노릇인데... 키워드로 알림을 만들어 놓아야
하려나

#### Regacy

기존양식 사용하는게 마음에 안드는 이유
내가 필요해서 만든 항목이 아니 와닿지 않는다

SWOT같은 분석 방법론이 마음에 안드는 이유
그 안에 들지 않은 더 중요한 내용을 놓치고 있는 것 같아서

공통
일일이 기억할만큼 통찰력 있는 내용이 아닌 것 같아서
#collection


#### 생각난걸 바로 만들고 점점 개선시키려면

바로 만드는 것이 빨라야 한다 -> 템플릿
개선 -> 변화하기 쉬운 간단한 형태여야 한다

#### 구글은 그들의 사이드 프로젝트를 어떻게 관리하나?

그냥 사람들 입소문으로 전달하나
레포지토리에 묶여있나
새로운 툴을 만들어서 관리하나

검색 시 너무 많은 데이터가 문제라면
필터를 많이 만들어서 노이즈를 제거하고 필터를 조금씩 푼다

적은 데이터라면 비슷한 영역을 캐치한다

#### 쿠팡이 자체적으로 만든 서킷브레이커와 api gateway

직접 만든 사람들이 관리할 때는 잘 돌아가겠지만 사람이 바뀌면 기존 서비스보다 잘 돌아갈지는 의문이 든다
메뉴얼이나 구조가 잘 만들어져있으면 더 쉽게 관리가 되겠지만.

에러 감지 시스템에서 반복되는 오인식은 정인식이 되었을 때 무심코 넘기게 하는 사람이라서 생기는 문제가 있다
기계의 문제 + 사람의 문제이긴 하다

사람이 유연한 대처가 가능하지만 사람에게 어느 역할까지 맡겨야 좋을지는 모르겠다.
사람과 기계가 잘 상호작용이 이루어져야 할텐데

#### 그동안의 리소스를 이용하는 것 vs 리소스와 별개로 새로운 것을 만드는 것

쌓고 쌓는 방식은 혼잡성을 증가시키고 옛날 것이 묻힌다

모듈 방식은 마이크로서비스. 이 또한 혼잡성을 증가시킨다

- 내가 kustomize를 안쓰고 싶어하는 이유가 기존의 리소스를 활용하지 않고 독자적인 것으로 만들어져서 너무 국소적이고, 나만 쓰게 될 것 같고, 새로운 것을 외워야하는 느낌이 들어서인데, 회사용 툴을 만들게 되면 이런 느낌을 주지 않을까

#### CRUD

기존에는 생성, 수정, 삭제, 조회 모두 API로 요청을 받아 처리하고 응답을 보내고 있었습니다. 하지만 분리를 하며 다음과 같은 이유로 조회를 제외한 나머지 동작들은 모두 이벤트로 동작하도록 수정했습니다.

- 조회 외에는 응답을 받을 필요가 없다.
- 조회 외에는 실시간으로 처리가 될 필요가 없다.
- 이벤트 방식으로 구현하면 외부 서비스의 의존성을 격리 시킬 수 있다.
  https://blog.dramancompany.com/2022/01/java-기반의-알림-서비스로-msa-전환기/

#### ETC

https://news.hada.io/topic?id=9723
소프트웨어 개발의 가장 어려운 점은 코딩이 아니라 요구사항

ai 가 잘 할 수 있는 것. 잘 모른다. 데이터로 할 수 있는 것. 많은 시간이 필요한 것?

세부적인 디테일이 아니라 큰 범위에서의 디테일도 있을 수 있다?

- 프로덕트 디자이너는 프로그램 내부를 알 필요 없이 자신이 아는 추상화된 부분에서 작업을 한다

소프트웨어에서는 한 동작을 바꿀 때 다른 동작이 영향을 적게 받게 하는 것이 좋다

#### 어떻게 정보를 공유하고 확산하는 것이 효과적일까

건물 붕괴 사고 후 법이 개정되면 하도급 업체까지 그 정보를 다 알 수 있을까?
새로운 무엇인가가 나오면 그것에 대해 어떻게 알 수 있을까? 관리자가 따로 있다면
그 사람은 새로운 것을 계속 확인해야하니까 알 수 있다고 해도 일반 노동자들이 그
새로운 정보를 계속 확인하지는 않을 것 같다. 그렇다고 정부 사이트에 새로운
소식들을 계속 올린다면 정부페이지만 확인하면 된다는 인식을 가지고 확인할 수
있겠지만 정부 사이트에 올라오는 글들이 너무 많아지면 정작 자신에게 필요한 정보를
못 찾을 수도 있다.





#### why I choose this company
- vision can growth with me
- skill set is what I want to improve
    - large scale traffic
- industry is interest to me
- 내가 원하는 기술을 쓰는 회사
- 내가 해보고 싶은 것을 하는 회사
- 좋은 아이템과 좋은 사람을 가지고 있는 회사
- 좋은 사람은 공유하는 글, 채용 프로세스(사용하는 기술도 여기 있다)로 파악, 좋은 아이템은 회사 소개에 항상 있다
- 좋은 실적까지 있다면 금상첨화
[[Economics]]

what is the condition that selects the company state?
1. trendy
2. I want to challenge a pair programming
3. I want to manage a lot of people used service
4. I want to deploy for big traffic stream infra
- 회사가 가진 매력을 알고 싶다
- 같이 일할 팀원들이 어떻게 일하는지 알고 싶다
- 회사의 분위기

#### 이 회사에서 할 수 있는 것

일을 처리하는 능력 (계획 실행 확인)
주변사람의 장점을 파악해서 그 장점을 내 습관으로 만들고 안좋은 점은 피하는 삶을 산다

존경할만한 사람이 있는 회사에 취직해라

- 지금 직장은 존경하고 배울것이 많은 회사이다.
  형들과 얘기를 많이 하면서 많은 것을 가져와야겠다.
  배울 수 있는 것들을 최대한 이끌어 내야 한다.

- 회사의 지식과 정보를 다 데이터화 시켜놓자
- 홍보는 제품을 소개하면서 회사도 소개시켜야 한다
- 글을 볼 때 글을 쓴 사람을 알게 되면 내용에 더 집중하게 된다
