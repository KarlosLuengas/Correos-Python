@extends('inicio')
@section('con')


@extends('adminlte::page')

@section('title', 'Dashboard')

@section('content_header')
<?php
$sessionusuario = session('sessionusuario');
?>

<div class="card text-white bg-primary mb-8" style="max-width: 80rem;">
  <div class="card-header">Bienvenido</div>
  <div class="card-body">
    <h4 class="card-title"><?php echo $sessionusuario ?></h4>
  </div>
</div>
    <h1>Reportes</h1>
@stop

@section('content')

<div class="container">
@if(Session::has('mensaje'))
  <div class="alert alert-primary">{{Session::get('mensaje')}}</div>
@endif
    <br>
<table class="table">
  <thead class="thead-dark">
    <tr>
      <th scope="col">Id</th>
      <th scope="col">Nombre</th>
      <th scope="col">Contrase単a</th>
      <th scope="col">Activo</th>
      <th scope="col">Operaciones</th>
    </tr>
  </thead>
  <tbody>
    @foreach($consulta as $c)
    <tr>
      <th>{{$c->idu}}</th>
      <td>{{$c->nombre}}</td>
      <td>{{$c->pasw}}</td>
      <td>{{$c->activo}}</td>
      <td>
        <a href="{{route('reinicia',['idu'=>$c->idu])}}">
          <button type="button" class="btn btn-primary">Reiniciar</button>
        </a>
      </td>
    </tr>
    @endforeach
  </tbody>
</table>
</div>

@stop

@section('css')
    <link rel="stylesheet" href="/css/admin_custom.css">
@stop

@section('js')
    <script> console.log('Hi!'); </script>
@stop

@stop